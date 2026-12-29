# This script will be used by SA team to:
# Test the following functionalities work well together:
# 1. terraform
# 2. cloud register
# 3. cloud functional verification

# Prerequisites:
# 1. (for AWS) Use the AWS credentials that you want to create resources in.
#    (for GCP) It will need your GCP credentials as you run.
# 2. Use the anyscale credentials that you want to register the cloud to.
# 3. Have terraform installed and python package python_terraform installed.
# 4. Run this script in product repo.

from datetime import datetime
import os
import re
import subprocess
import sys
import threading
import argparse
import boto3
from google.cloud import storage
import time
from rich.progress import (
    BarColumn,
    Progress,
    SpinnerColumn,
    TextColumn,
    TimeElapsedColumn,
)
from rich.logging import RichHandler
from rich.console import Group
from rich.live import Live
import logging
import anyscale
from anyscale.controllers.cloud_controller import CloudController
from anyscale.job.models import JobConfig
from python_terraform import Terraform, IsFlagged, IsNotFlagged

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[
        RichHandler(
            show_path=False,
            enable_link_path=False,
            rich_tracebacks=True,
            tracebacks_suppress=[CloudController, Terraform],
        )
    ],
)
logger = logging.getLogger("rich")


# Feel free to edit the following variables for AWS
def _get_terraform_anyscale_v2_e2e_public_vars_aws():
    """Get the variables for the aws terraform apply.
    The variables are required by the terraform as input variables.
    """
    return {
        "aws_region": "us-east-2",
        "common_prefix": "e2etest-tf-",
        "customer_ingress_cidr_ranges": "0.0.0.0/0",
    }


# Feel free to edit the following variables for GCP
def _get_terraform_anyscale_v2_e2e_public_vars_gcp(
    billing_account_id: str, anyscale_org_id: str, root_folder_number: str
):
    """Get the variables for the gcp anyscale-v2-commonname terraform apply.
    The variables are required by the terraform as input variables.
    """
    return {
        "anyscale_google_region": "us-central1",
        "anyscale_google_zone": "us-central1-a",
        "anyscale_org_id": anyscale_org_id,  # Anyscale org id.
        "customer_ingress_cidr_ranges": "0.0.0.0/0",  # Suggested by the terraform.  # noqa: E501
        "root_folder_number": root_folder_number,  # This is the folder id of the folder "cloud-setup-terraform-test" in gcp.  # noqa: E501
        "billing_account_id": billing_account_id,
    }


def _terraform_init(tf: Terraform):
    """Run terraform init."""
    logger.info("Running: terraform init")
    try:
        return_code, stdout, stderr = tf.init()
        logger.info("  Succesfull: terraform init")
        return return_code, stdout, stderr
    except Exception as e:
        logger.error(f"Error running terraform init: {e}")
        raise e


def _terraform_folder(repo_name: str, branch_name: str, local_path: str):
    """Return the folder to run Terraform in, cloning the repo if needed."""
    # These change what Terraform reads, so the state check could miss resources.
    overrides = sorted(
        name
        for name, value in os.environ.items()
        if value
        and (
            name in ("TF_CLI_ARGS", "TF_WORKSPACE", "TF_DATA_DIR")
            or name.startswith("TF_CLI_ARGS_")
        )
    )
    if overrides:
        raise RuntimeError(
            f"Unset these environment variables and run again: {', '.join(overrides)}"
        )

    if local_path:
        logger.debug("Using local path...")
    else:
        # If git reports that the destination path already exists, check that the
        # Terraform state in that clone lists nothing before you remove it.
        logger.info("Cloning the repo...")
        repo_url = f"https://github.com/anyscale/{repo_name}/"
        subprocess.check_call(["git", "clone", repo_url])
        # Checkout to a specific branch
        subprocess.check_call(["git", "checkout", branch_name], cwd=repo_name)
        local_path = os.path.join(repo_name, "test", "anyscale-v2-e2e-public-test")

    if not os.path.isdir(local_path):
        raise RuntimeError(
            f"Terraform folder does not exist: {os.path.abspath(local_path)}"
        )
    return local_path


def _check_no_existing_resources(tf: Terraform):
    """Raise unless the Terraform state is empty, so destroy only removes our resources."""
    folder = os.path.abspath(tf.working_dir)
    return_code, stdout, stderr = tf.cmd("state list", no_color=IsFlagged)
    if return_code != 0:
        if "No state file was found" in stderr:
            return
        raise RuntimeError(f"Error reading the Terraform state in {folder}: {stderr}")
    if stdout.strip():
        raise RuntimeError(
            f"Terraform state in {folder} already lists resources. "
            "Clean up the existing resources first."
        )


def _terraform_apply(tf: Terraform, expected_time: int, variables: dict):
    """Run terraform apply."""
    logger.info(f"Running: terraform apply (approx. time: {expected_time} min)")
    try:
        return_code, stdout, stderr = tf.apply(
            skip_plan=True,
            capture_output=True,
            var=variables,
        )

        if return_code == 0:
            logger.info("  Succesfull: terraform apply")
        else:
            logger.error("  Failed: terraform apply")
            logger.error(stdout)
            logger.error(stderr)

        logger.debug(stdout)
        return return_code, stdout, stderr
    except Exception as e:
        logger.error(f"Terraform apply failed: {e}")
        raise e


def _terraform_destroy(tf: Terraform, variables: dict):
    """Run terraform destroy."""
    logger.info("Running: terraform destroy")
    try:
        return_code, stdout, stderr = tf.destroy(
            capture_output=True,
            auto_approve=IsFlagged,
            force=IsNotFlagged,
            var=variables,
        )

        if return_code == 0:
            logger.info("  Succesfull: terraform destroy")
        else:
            logger.error("  Failed: terraform destroy")
            logger.error(stdout)
            logger.error(stderr)

        logger.debug(stdout)
        return return_code, stdout, stderr
    except Exception as e:
        logger.error(f"Error running terraform destroy: {e}")
        raise e


REGISTER_TIMEOUT_SECONDS = 15 * 60


def _anyscale_cloud_register(provider: str, cloud_name: str, options: dict):
    """Register a cloud with `anyscale cloud register`.

    Uses the CLI of the Python running this script. Raises if an option has no
    value, or if registration fails or takes too long.
    """
    # The CLI fills in a default for some missing options, such as the region.
    missing = [f"--{key}" for key, value in options.items() if not value]
    if missing:
        raise RuntimeError(f"Registration options have no value: {', '.join(missing)}")

    command = [
        sys.executable,
        "-u",  # Unbuffered, so the CLI output is logged as it arrives.
        "-m",
        "anyscale.scripts",
        "cloud",
        "register",
        f"--provider={provider}",
        f"--name={cloud_name}",
        "--yes",
        "--skip-verifications",
    ]
    command += [f"--{key}={value}" for key, value in options.items()]

    process = subprocess.Popen(
        command,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )

    def _log_output():
        for line in process.stdout:
            logger.info(line.rstrip())

    # Read in a thread, so the time limit applies even if the CLI prints nothing.
    reader = threading.Thread(target=_log_output, daemon=True)
    reader.start()
    try:
        process.wait(timeout=REGISTER_TIMEOUT_SECONDS)
    except subprocess.TimeoutExpired:
        raise RuntimeError(
            "anyscale cloud register did not finish within "
            f"{REGISTER_TIMEOUT_SECONDS // 60} minutes and was stopped"
        ) from None
    finally:
        process.kill()  # Does nothing if the CLI has already exited.
        process.wait()
        reader.join(timeout=10)

    if process.returncode != 0:
        raise RuntimeError(
            f"anyscale cloud register exited with code {process.returncode}"
        )


def _anyscale_cloud_verify(cloud_controller: CloudController, cloud_name: str):
    """Run Functional Verify on the Anyscale Cloud."""
    logger.info("Starting: Anyscale functional test")
    try:
        verified = cloud_controller.verify_cloud(
            cloud_name=cloud_name,
            cloud_id=None,
            strict=True,
            # Change functional_verify="workspace,service" once service is ready.
            # Requires user confirmation to proceed or setting yes=True
            functional_verify="workspace,service",
            yes=True,
        )
        if verified is not True:
            logger.error("  Failed: Anyscale cloud verification")
            return 1
        logger.info("  Completed: Anyscale Cloud verified successfully")
        return 0
    except Exception as e:
        logger.error(f"  Error verifying cloud: {e}")
        return 1


def _anyscale_job_verify(cloud_name: str):
    """Run Functional Verify on the Anyscale Cloud."""
    logger.info("Starting: Anyscale Job - functional test")

    # Define the job configuration
    config = JobConfig(
        name="e2e-job-test",
        entrypoint="python main-job-test.py",
        cloud=cloud_name,
        working_dir="./anyscale-job",
    )

    try:
        # Submit the job
        job_id = anyscale.job.submit(config)

        # Wait for the job to finish
        anyscale.job.wait(id=job_id)

        # Get the job status
        job_status = anyscale.job.status(id=job_id)

        # Check if the job succeeded or failed
        if job_status.state == "SUCCEEDED":
            logger.info("  Completed: Anyscale Job completed successfully")
            return 0
        elif job_status.state == "FAILED":
            logger.error("  Error: Anyscale Job failed")
            return 1
        else:
            logger.error(f"  Job is in state: {job_status.state}")
            return 1
    except Exception as e:
        logger.error(f"  Error running Anyscale Job: {e}")
        return 1


def _anyscale_cloud_delete(cloud_controller: CloudController, cloud_name: str):
    """Delete the cloud from anyscale."""
    logger.info("Running: anyscale cloud delete")
    try:
        cloud_controller.delete_cloud(
            cloud_name=cloud_name,
            cloud_id="",
            skip_confirmation=True,
        )
        logger.info("  Cloud deleted successfully")

        _sleep_timer(60)
        return 0
    except Exception as e:
        logger.info(f"Error deleting anyscale cloud: {e}")
        return 1


# def _terraform_output(tf: Terraform):
#     """Run terraform output."""
#     try:
#         return_code, stdout, stderr = tf.output(capture_output=True)
#         # result = subprocess.run(
#         #     ["terraform", "output", "-json"],
#         #     capture_output=True,
#         #     cwd=working_dir,
#         #     text=True,
#         # )
#         return return_code, stdout, stderr
#     except Exception as e:
#         logger.error(f"Error running terraform output: {e}")
#         raise e


def _parse_registration_command(input_string):
    """Parse the registration command from the terraform output."""
    pattern = r"EOT\n(.*?)EOT"
    match = re.search(pattern, input_string, re.DOTALL)
    if not match:
        return None

    registration_command = match.group(1)
    logger.debug(f"registration_command: {registration_command}")
    return _parse_options(registration_command)


def _parse_options(input_string):
    """Parse the options from the registration command."""
    matches = re.findall(r"--(\S+?)\s(\S+)", input_string)
    return {key: value.strip() for key, value in matches}


def _sleep_timer(seconds: int):
    """Sleep for the given number of seconds."""
    logger.info(f"Sleeping for {seconds} seconds")
    step_task_id = step_progress.add_task(
        f"Sleeping for {seconds} seconds", total=seconds
    )
    for i in range(seconds):
        step_progress.update(step_task_id, advance=1)
        time.sleep(1)
    step_progress.stop_task(step_task_id)
    step_progress.update(step_task_id, visible=False)


def start_aws_test(branch_name: str, local_path: str):
    logger.info("Applying anyscale_v2_e2e_public aws terraform")

    local_path = _terraform_folder(
        "terraform-aws-anyscale-cloudfoundation-modules", branch_name, local_path
    )

    # Every step counts as failed until it succeeds.
    apply_attempted = False
    cloud_controller = None
    tf_apply_return_code = 1
    register_cloud_return_code = 1
    wait_for_cloud_return_code = 1
    verify_cloud_return_code = 1
    delete_cloud_return_code = 1
    empty_bucket_return_code = 1
    tf_destroy_return_code = 1

    tf = Terraform(working_dir=local_path)

    try:
        with live:
            task_id = e2e_progress.add_task("", total=100)

            e2e_progress.update(task_id, description="Running: terraform init")
            tf_init_return_code, stdout, stderr = _terraform_init(tf)
            if tf_init_return_code != 0:
                raise RuntimeError(f"Error initializing terraform: {stderr}")
            _check_no_existing_resources(tf)

            e2e_progress.update(
                task_id,
                description="Running: terraform apply",
                advance=20,
            )
            apply_attempted = True
            tf_apply_return_code, stdout, stderr = _terraform_apply(
                tf,
                5,
                _get_terraform_anyscale_v2_e2e_public_vars_aws(),
            )

            ## Register the cloud.
            if tf_apply_return_code == 0:
                logger.info("Applied Terraform: anyscale_v2_e2e_public")

                ## Gather information for registration
                cloud_name = f"test_terraform_anyscale_v2_e2e_public_aws_{datetime.now().isoformat()}"  # noqa: E501
                stdout_dict = _parse_registration_command(stdout)
                s3_bucket_id = stdout_dict.get("s3-bucket-id")
                logger.info(f"stdout_dict: {stdout_dict}")

                e2e_progress.update(
                    task_id,
                    description="Registering Anyscale AWS cloud...",
                    advance=40,
                )
                try:
                    cloud_controller = CloudController()
                    _anyscale_cloud_register(
                        "aws",
                        cloud_name,
                        {
                            "region": stdout_dict.get("region"),
                            "vpc-id": stdout_dict.get("vpc-id"),
                            "subnet-ids": stdout_dict.get("subnet-ids"),
                            "file-storage-id": stdout_dict.get("efs-id"),
                            "anyscale-iam-role-id": stdout_dict.get("anyscale-iam-role-id"),
                            "instance-iam-role-id": stdout_dict.get("instance-iam-role-id"),
                            "security-group-ids": stdout_dict.get("security-group-ids"),
                            "cloud-storage-bucket-name": s3_bucket_id,
                        },
                    )
                    logger.info("  Cloud registered successfully")
                    register_cloud_return_code = 0
                except Exception as e:
                    logger.error(f"Error registering cloud: {e}")
                    register_cloud_return_code = 1

            if register_cloud_return_code == 0:
                e2e_progress.update(
                    task_id,
                    description="Sleeping: Waiting for Anyscale resources",
                    advance=30,
                )
                # pause for 3 min to wait for Anyscale to be ready
                _sleep_timer(60 * 3)
                e2e_progress.update(
                    task_id,
                    description="Proceeding with Anyscale functional test",
                    completed=100,
                )
                e2e_progress.stop_task(task_id)
                wait_for_cloud_return_code = 0

        if wait_for_cloud_return_code == 0:
            verify_cloud_return_code = _anyscale_cloud_verify(cloud_controller, cloud_name)

        with live:
            task_id = e2e_progress.add_task("", total=100)

            ## Delete the cloud.
            if register_cloud_return_code == 0:
                e2e_progress.update(task_id, description="Deleting Anyscale AWS cloud...")
                delete_cloud_return_code = _anyscale_cloud_delete(
                    cloud_controller, cloud_name
                )

                ## Emptying the bucket.
                e2e_progress.update(
                    task_id,
                    description=f"Emptying bucket {s3_bucket_id}...",
                    advance=30,
                )
                s3_client = boto3.client("s3")
                object_response_paginator = s3_client.get_paginator("list_object_versions")
                delete_marker_list = []
                version_list = []
                for object_response_itr in object_response_paginator.paginate(
                    Bucket=s3_bucket_id
                ):
                    if "DeleteMarkers" in object_response_itr:
                        for delete_marker in object_response_itr["DeleteMarkers"]:
                            delete_marker_list.append(
                                {
                                    "Key": delete_marker["Key"],
                                    "VersionId": delete_marker["VersionId"],
                                }
                            )

                    if "Versions" in object_response_itr:
                        for version in object_response_itr["Versions"]:
                            version_list.append(
                                {"Key": version["Key"], "VersionId": version["VersionId"]}
                            )

                for i in range(0, len(delete_marker_list), 1000):
                    response = s3_client.delete_objects(
                        Bucket=s3_bucket_id,
                        Delete={"Objects": delete_marker_list[i : i + 1000], "Quiet": True},
                    )
                    logger.debug(response)

                for i in range(0, len(version_list), 1000):
                    response = s3_client.delete_objects(
                        Bucket=s3_bucket_id,
                        Delete={"Objects": version_list[i : i + 1000], "Quiet": True},
                    )
                    logger.debug(response)

                logger.info(f"S3 bucket {s3_bucket_id} emptied successfully")
                empty_bucket_return_code = 0
    finally:
        with live:
            ## Destroy the terraform.
            try:
                if apply_attempted:
                    e2e_progress.update(
                        task_id,
                        description="Running: terraform destroy",
                        advance=40,
                    )
                    tf_destroy_return_code, stdout, stderr = _terraform_destroy(
                        tf, variables=_get_terraform_anyscale_v2_e2e_public_vars_aws()
                    )

                    if tf_destroy_return_code == 0:
                        logger.info("Destroyed anyscale_v2_e2e_public aws terraform successfully")
                    logger.debug(stdout)
            except Exception as e:
                logger.error(f"Error destroying terraform resources: {e}")

            e2e_progress.update(task_id, description="E2E test complete!", completed=100)

            if (
                delete_cloud_return_code != 0
                or wait_for_cloud_return_code != 0
                or register_cloud_return_code != 0
                or verify_cloud_return_code != 0
                or empty_bucket_return_code != 0
                or tf_destroy_return_code != 0
                or tf_apply_return_code != 0
            ):  # noqa: E501
                raise RuntimeError("E2E test failed")


def start_gcp_test(
    branch_name: str,
    local_path: str,
    gcp_billing_id: str,
    anyscale_org_id: str,
    root_folder_number: str,
):
    logger.info("Applying anyscale_v2_e2e_public gcp terraform")

    local_path = _terraform_folder(
        "terraform-google-anyscale-cloudfoundation-modules", branch_name, local_path
    )

    # Every step counts as failed until it succeeds.
    apply_attempted = False
    cloud_controller = None
    tf_apply_return_code = 1
    register_cloud_return_code = 1
    wait_for_cloud_return_code = 1
    verify_cloud_return_code = 1
    delete_cloud_return_code = 1
    empty_bucket_return_code = 1
    tf_destroy_return_code = 1

    tf = Terraform(working_dir=local_path)

    try:
        with live:
            task_id = e2e_progress.add_task("", total=100)

            e2e_progress.update(task_id, description="Running: terraform init")
            tf_init_return_code, stdout, stderr = _terraform_init(tf)
            if tf_init_return_code != 0:
                raise RuntimeError(f"Error initializing terraform: {stderr}")
            _check_no_existing_resources(tf)

            e2e_progress.update(
                task_id,
                description="Running: terraform apply",
                advance=20,
            )
            apply_attempted = True
            tf_apply_return_code, stdout, stderr = _terraform_apply(
                tf,
                10,
                _get_terraform_anyscale_v2_e2e_public_vars_gcp(
                    billing_account_id=gcp_billing_id,
                    anyscale_org_id=anyscale_org_id,
                    root_folder_number=root_folder_number,
                ),
            )

            if tf_apply_return_code == 0:
                logger.info("Applied Terraform: anyscale_v2_e2e_public")

                # pause for GCP to be ready
                _sleep_timer(60)
                e2e_progress.update(
                    task_id,
                    description="Registering Anyscale GCP cloud...",
                    completed=10,
                )

                ## Gather information for registration
                cloud_name = f"test_terraform_anyscale_v2_e2e_public_gcp_{datetime.now().isoformat()}"  # noqa: E501
                stdout_dict = _parse_registration_command(stdout)
                logger.debug(f"Parsed stdout_dict: {stdout_dict}")
                logger.info("Registering gcp cloud...")
                bucket_name = stdout_dict.get("cloud-storage-bucket-name")
                try:
                    cloud_controller = CloudController()
                    _anyscale_cloud_register(
                        "gcp",
                        cloud_name,
                        {
                            "region": stdout_dict.get("region"),
                            "project-id": stdout_dict.get("project-id"),
                            "vpc-name": stdout_dict.get("vpc-name"),
                            "subnet-names": stdout_dict.get("subnet-names"),
                            "file-storage-id": stdout_dict.get("filestore-instance-id"),
                            "filestore-location": stdout_dict.get("filestore-location"),
                            "anyscale-service-account-email": stdout_dict.get(
                                "anyscale-service-account-email"
                            ),
                            "instance-service-account-email": stdout_dict.get(
                                "instance-service-account-email"
                            ),
                            "provider-name": stdout_dict.get("provider-name"),
                            "firewall-policy-names": stdout_dict.get(
                                "firewall-policy-names"
                            ),
                            "cloud-storage-bucket-name": bucket_name,
                        },
                    )
                    logger.info("Cloud registered successfully")
                    register_cloud_return_code = 0
                except Exception as e:
                    logger.info(f"Error registering gcp cloud: {e}")
                    register_cloud_return_code = 1

            if register_cloud_return_code == 0:
                e2e_progress.update(
                    task_id,
                    description="Sleeping: Waiting for Anyscale resources",
                    advance=30,
                )
                # pause for 3 min to wait for Anyscale to be ready
                _sleep_timer(60 * 3)
                e2e_progress.update(
                    task_id,
                    description="Proceeding with Anyscale functional test",
                    completed=100,
                )
                e2e_progress.stop_task(task_id)
                wait_for_cloud_return_code = 0

        ## Verify the cloud.
        if wait_for_cloud_return_code == 0:
            cloud_verify_return_code = _anyscale_cloud_verify(cloud_controller, cloud_name)
            job_return_code = _anyscale_job_verify(cloud_name=cloud_name)
            if cloud_verify_return_code == 1 or job_return_code == 1:
                verify_cloud_return_code = 1
            else:
                verify_cloud_return_code = 0

        with live:
            task_id = e2e_progress.add_task("", total=100)
            e2e_progress.update(
                task_id,
                description="Sleeping: Waiting for Anyscale resources",
                advance=10,
            )
            _sleep_timer(60 * 1)
            ## Delete the cloud.
            if register_cloud_return_code == 0:
                e2e_progress.update(task_id, description="Deleting Anyscale cloud...")
                delete_cloud_return_code = _anyscale_cloud_delete(
                    cloud_controller, cloud_name
                )

                # Emptying bucket
                e2e_progress.update(
                    task_id,
                    description=f"Emptying bucket {bucket_name}...",
                    advance=20,
                )
                try:
                    storage_client = storage.Client()
                    bucket = storage_client.bucket(bucket_name)

                    # get all objects and delete them
                    blobs = list(bucket.list_blobs())
                    blobs_count = len(blobs)

                    step_task_id = step_progress.add_task(
                        f"Emptying bucket: {bucket_name}", total=blobs_count
                    )

                    for blob in blobs:
                        blob.delete()
                        step_progress.update(step_task_id, advance=1)

                    logger.info(f"Bucket {bucket_name} emptied successfully")
                    empty_bucket_return_code = 0
                    step_progress.stop_task(step_task_id)
                    step_progress.update(step_task_id, visible=False)

                except Exception as e:
                    logger.info(f"Error emptying bucket {bucket_name}: {e}")
    finally:
        with live:
            # Destroy the terraform.
            try:
                if apply_attempted:
                    e2e_progress.update(
                        task_id,
                        description="Running: terraform destroy",
                        advance=40,
                    )
                    tf_destroy_return_code, stdout, stderr = _terraform_destroy(
                        tf,
                        _get_terraform_anyscale_v2_e2e_public_vars_gcp(
                            billing_account_id=gcp_billing_id,
                            anyscale_org_id=anyscale_org_id,
                            root_folder_number=root_folder_number,
                        ),
                    )
                    if tf_destroy_return_code == 0:
                        logger.info("Destroyed anyscale_v2_e2e_public gcp terraform successfully")
                    logger.debug(stdout)
            except Exception as e:
                logger.error(f"Error destroying terraform resources: {e}")

            e2e_progress.update(task_id, description="E2E test complete!", completed=100)

            if (
                delete_cloud_return_code != 0
                or wait_for_cloud_return_code != 0
                or register_cloud_return_code != 0
                or verify_cloud_return_code != 0
                or empty_bucket_return_code != 0
                or tf_destroy_return_code != 0
                or tf_apply_return_code != 0
            ):  # noqa: E501
                raise RuntimeError("E2E test failed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--cloud-provider",
        "-c",
        required=True,
        type=str.lower,
        dest="cloudProvider",
        help="The cloud provider to use",
    )
    parser.add_argument(
        "--gcp-billing-id",
        "-g",
        type=str,
        dest="gcpBillingId",
        help="The GCP billing id to use",
    )
    parser.add_argument(
        "--anyscale-org-id",
        "-o",
        type=str,
        dest="anyscaleOrgId",
        help="The Anyscale org id to use",
    )
    parser.add_argument(
        "--root-folder-number",
        "-r",
        type=str,
        dest="rootFolderNumber",
        help="The root folder number to use",
    )
    argGroup = parser.add_mutually_exclusive_group(required=True)
    argGroup.add_argument(
        "--branch-name",
        "-b",
        type=str,
        dest="branchName",
        help="The branch name to use",
    )
    argGroup.add_argument(
        "--local_path",
        "-l",
        type=str,
        dest="localPath",
        help="The local path to use",
    )
    # branch_name = input("What is your branch name? ")
    args, _ = parser.parse_known_args()
    cloud_provider = args.cloudProvider
    branch_name = args.branchName
    local_path = args.localPath

    e2e_progress = Progress(
        TimeElapsedColumn(),
        BarColumn(),
        TextColumn("[bold blue]{task.description}"),
    )
    step_progress = Progress(
        SpinnerColumn(),
        TimeElapsedColumn(),
        BarColumn(),
        TextColumn("[bold blue]{task.description}"),
    )

    progress_group = Group(step_progress, e2e_progress)
    live = Live(progress_group, refresh_per_second=10)
    if cloud_provider == "aws":
        start_aws_test(branch_name, local_path)
    elif cloud_provider == "gcp":
        gcp_billing_id = args.gcpBillingId
        if not gcp_billing_id:
            raise RuntimeError(
                "Please provide the GCP billing id with --gcp-billing-id"
            )
        anyscale_org_id = args.anyscaleOrgId
        if not anyscale_org_id:
            raise RuntimeError(
                "Please provide the Anyscale org id with --anyscale-org-id"
            )
        root_folder_number = args.rootFolderNumber
        if not root_folder_number:
            raise RuntimeError(
                "Please provide the root folder number with --root-folder-number"
            )
        start_gcp_test(
            branch_name, local_path, gcp_billing_id, anyscale_org_id, root_folder_number
        )
    else:
        raise RuntimeError(f"Unsupported cloud provider: {cloud_provider}")
