# anyscale-v2-existingidentityfederation example

This example builds the Google Cloud resources that an Anyscale Cloud runs on in a project that you already have, all
sharing a common name (a standard prefix and a random suffix), and registers the cloud with the Anyscale provider in the
same apply. Anyscale signs in through a workload identity provider that you already have. Terraform doesn't create,
change or delete that provider.

## Warning: importing can replace a live cloud

If you already registered these resources with the Anyscale CLI, setting `anyscale_cloud_id` makes Terraform import that
cloud. This works only for an Anyscale Cloud on Google Cloud that runs on virtual machines, not on Kubernetes. **If the
live cloud differs from this configuration in any of these, applying deletes the live cloud and creates a new one:**

- the cloud provider (Google Cloud) or the compute stack (virtual machines)
- the region
- the Google Cloud project (`existing_project_id`)
- the workload identity provider (`existing_workload_identity_provider_name`)
- the VPC
- the Shared VPC host project (this example sets none, so a live cloud that has one is replaced)
- the Memorystore instance (this example sets none, so a live cloud that has one is replaced)
- the private network flag (this example registers a public cloud)
- the service account that Anyscale signs in as (the access service account)

**Apply an import only when the plan says `1 to import` and `0 to destroy`.** If the plan says `forces replacement` or
`must be replaced`, stop, and make the configuration match the live cloud. A deleted cloud can't be restored. Follow
[If you already registered this cloud with the CLI](#if-you-already-registered-this-cloud-with-the-cli).

Changing `existing_project_id`, `existing_workload_identity_provider_name` or `anyscale_google_region` later also
replaces the cloud. Write the provider's full name with the project number. The same name with the project ID also
counts as a change.

## What it builds

- Enabling Cloud APIs on the Project
- Cloud Storage Bucket - Standard
- IAM Roles, for an existing workload identity pool and provider, which can be in another project
- VPC with publicly routed subnets (no internal)
- VPC Firewall
- FileStore
- An Anyscale Cloud that uses the resources above

## Before you start

You need:

- Terraform 1.9.0 or later, or OpenTofu 1.9.0 or later. The commands below use `terraform`; `tofu` works the same.
- Google Cloud credentials that the Google provider can read, for example from `gcloud auth application-default login`,
  with permission to create these resources in the existing project.
- An existing Google Cloud project.
- An existing workload identity provider that [accepts your Anyscale
  organization](#check-the-workload-identity-provider).
- An Anyscale token. Install the Anyscale CLI and run `anyscale login`, which writes the token file the provider
  reads, or export `ANYSCALE_CLI_TOKEN`. Don't put the token in a `.tf` or `.tfvars` file.

**The token chooses the Anyscale organization that the cloud is registered in.** It doesn't change who can sign in to
the Google Cloud project, because the existing provider decides that. If you later plan with a token for another
organization and `anyscale_cloud_id` isn't set, the plan adds a second cloud in that organization. Once
`anyscale_cloud_id` is set, a normal plan or apply stops with an error instead. **Destroy has no such protection**: with
the wrong token, a plain `terraform destroy` can delete the Google Cloud resources and leave the cloud behind. Delete in
two steps, as in [Delete the cloud](#delete-the-cloud).

### Check the workload identity provider

Terraform doesn't check that the existing provider accepts your organization. If it doesn't, Anyscale can't sign in to
the project. Read the provider's condition before you apply:

```sh
gcloud iam workload-identity-pools providers describe <provider ID> \
  --workload-identity-pool=<pool ID> --location=global --project=<project ID> \
  --format='value(name, aws.accountId, attributeCondition)'
```

- The name is the value for `existing_workload_identity_provider_name`. It holds the project number.
- The provider must be an AWS provider for Anyscale's AWS account, `525325868955`.
- The condition must accept your organization. The other examples in this repository create this one:

  ```text
  google.subject.startsWith("arn:aws:sts::525325868955:assumed-role/gcp_if_<Anyscale organization ID>")
  ```

  The example lets every identity in the pool use the Anyscale access service account, so this condition, and the
  conditions of any other providers in the same pool, decide who can use it.

**Keep the provider and its pool until the cloud is gone.** Anyscale signs in through them to delete the cloud. If
someone deletes them first, Google Cloud can restore them for 30 days.

## Create the cloud

These steps create a new cloud and new Google Cloud resources.

1. In a checkout of this repository, change to `examples/anyscale-v2-existingidentityfederation`, and create a
   `terraform.tfvars` file:

   ```hcl
   anyscale_cloud_name                      = "my-anyscale-cloud"
   anyscale_google_region                   = "us-central1"
   anyscale_google_zone                     = "us-central1-a"
   existing_project_id                      = "my-project"
   existing_workload_identity_provider_name = "projects/123456789012/locations/global/workloadIdentityPools/my-pool/providers/my-provider"
   customer_ingress_cidr_ranges             = "203.0.113.10/32"
   ```

   `anyscale_cloud_name` is the cloud's name, and it can't be changed later. Choose a name that no other cloud in your
   organization uses. Set `customer_ingress_cidr_ranges` to the addresses that need to reach your clusters.

2. Download the providers and review the plan:

   ```sh
   terraform init
   terraform plan
   ```

   A new stack should show the Google Cloud resources and one `anyscale_cloud` to add. If the plan warns that a cloud
   with this name already exists, stop. The warning doesn't block an apply, and applying takes over that cloud and can
   turn off its automatic user access, lineage tracking and aggregated logs.

   **Registering the same resources under a second name gives no warning.** The plan shows only `1 to add`. If these
   resources already belong to a cloud, import it instead.

3. Apply, then read the cloud's ID:

   ```sh
   terraform apply
   terraform output -raw anyscale_cloud_id
   ```

   A new service account's permissions can take a few minutes to work, so registering the cloud could fail with a
   permission error, although this is rare. If it does, wait and apply again. The plan may then replace the
   half-created cloud, which is safe because nothing has used it.

## Finish the setup

Set the cloud's ID in `terraform.tfvars`, and keep it set:

```hcl
anyscale_cloud_id = "cld_1234567890abcdef"
```

Then apply again:

```sh
terraform apply
```

These are in-place changes. They add the ID to the `anyscale-cloud-id` label on the bucket and Filestore, and to the
descriptions of the two service accounts. The plan should show no change to the cloud and nothing to destroy.

Until you set the ID, every plan warns that a cloud with this name already exists. That is your own cloud, so the
warning is expected, and setting the ID stops it. With the ID set, every normal plan and apply also checks that your token
can see a cloud with this ID and name, and stops if it can't. `terraform destroy` and `terraform plan -destroy` don't make
this check.

## If you already registered this cloud with the CLI

Read [the warning above](#warning-importing-can-replace-a-live-cloud) first. Start from the Terraform state that manages
these Google Cloud resources. If the plan would create the VPC or bucket, or add a cloud, stop and check the workspace,
state and inputs.

1. Add the existing cloud's name and ID to `terraform.tfvars`. `anyscale cloud list` shows both. Remove
   `anyscale_org_id`, since the organization now comes from the token.

   ```hcl
   anyscale_cloud_name = "my-existing-cloud"
   anyscale_cloud_id   = "cld_1234567890abcdef"
   ```

2. If the cloud has automatic user access, lineage tracking or aggregated logs turned on, add the matching lines to the
   `anyscale_cloud` resource in `cloud.tf` before you apply. Otherwise the apply turns them off.

   ```hcl
   auto_add_user            = true
   lineage_tracking_enabled = true
   aggregated_logs_enabled  = true
   ```

3. Run:

   ```sh
   terraform init -upgrade
   terraform plan
   ```

4. Read the plan. It must say `1 to import` and `0 to destroy`. If `anyscale_cloud_id` wasn't set before, it also changes
   the labels and descriptions listed in [Finish the setup](#finish-the-setup). If it changes a setting of the cloud that
   you want to keep, add that setting to `cloud.tf` and plan again.

5. Apply, and keep `anyscale_cloud_id` set:

   ```sh
   terraform apply
   ```

The import reads the cloud's primary resource. Don't import a cloud that uses these Google Cloud resources only as an
extra resource, added with `anyscale cloud resource create`.

The `registration_command` and `anyscale_cloud_resource_yaml` outputs are gone. To keep registering clouds with the CLI,
stay on the release of this module that you already use, or follow the [`anyscale-v2`](../anyscale-v2/) example.

## Delete the cloud

Delete the cloud first, check that it is gone, and only then delete the Google Cloud resources. This can't be undone,
and it also applies to a cloud that you imported. The existing project and workload identity provider stay.

**Don't run `terraform destroy` alone: it skips the check in step 3.** If Terraform wrongly counts the cloud as deleted,
the same run deletes the network and the service account that Anyscale signs in as while the cloud still exists.

1. Delete the cloud's services, stop its workloads, and back up anything you need from the bucket. Deleting a service
   can leave its load balancer behind; deleting the cloud removes it.
2. Delete only the cloud:

   ```sh
   terraform destroy -target=anyscale_cloud.this
   ```

   Answer `yes` only if the plan says `anyscale_cloud.this will be destroyed`, with the `id` you expect, and
   `1 to destroy`. The warning about resource targeting is expected. Deleting the cloud can take several minutes.

   If it says `No changes` instead, stop, and check the token and the Terraform state. It doesn't mean that the cloud is
   gone. With a wrong token, that run has also removed the cloud from the Terraform state, so the right token alone
   doesn't fix it. Switch to the right token, make sure `anyscale_cloud_id` is set, and run `terraform plan`. Apply only
   if it says `1 to import` and `0 to destroy`, and shows no change to the cloud itself. If `anyscale_cloud_id` wasn't
   set before, the label and description changes from [Finish the setup](#finish-the-setup) are expected. Then repeat
   this step.
3. Confirm in the Anyscale console, signed in to the organization that owns the cloud, that the cloud is gone.
   Terraform's own success isn't proof, because a deletion request that times out and is then refused access counts as
   deleted. If the cloud is still there, stop, and keep the Google Cloud resources: Anyscale needs them to delete it.
4. Empty the bucket, then delete the Google Cloud resources:

   ```sh
   terraform destroy
   ```

5. Remove `anyscale_cloud_id` from `terraform.tfvars` before you use this configuration again.

### If a plan can't find the cloud

With `anyscale_cloud_id` set, a normal plan or apply fails when the token can't see a cloud with that ID and name:

- `Resource precondition failed`, if the cloud is still in the Terraform state, or if the ID exists but the name is
  different. The provider may also warn `Cloud Treated As Deleted`.
- `Cannot import non-existent remote object`, if the cloud isn't in the state and the token can't see the ID.

The ID or name may be mistyped, the token may be wrong, or the cloud may have been deleted. **Check the ID, the name and
the token first.** Remove `anyscale_cloud_id` only after you have confirmed that the cloud is gone. Without the ID, the
next apply creates a new cloud, or takes over a cloud that the token can see and that has the same name. With another
organization's token, it creates the cloud in that organization.

<!-- BEGIN_TF_DOCS -->
## Requirements

| Name | Version |
| ---- | ------- |
| <a name="requirement_terraform"></a> [terraform](#requirement\_terraform) | >= 1.9.0 |
| <a name="requirement_anyscale"></a> [anyscale](#requirement\_anyscale) | >= 0.52.0 |
| <a name="requirement_google"></a> [google](#requirement\_google) | ~> 5.43 |

## Providers

| Name | Version |
| ---- | ------- |
| <a name="provider_anyscale"></a> [anyscale](#provider\_anyscale) | >= 0.52.0 |

## Modules

| Name | Source | Version |
| ---- | ------ | ------- |
| <a name="module_google_anyscale_v2_existingidentityfederation"></a> [google\_anyscale\_v2\_existingidentityfederation](#module\_google\_anyscale\_v2\_existingidentityfederation) | ../.. | n/a |

## Resources

| Name | Type |
| ---- | ---- |
| [anyscale_cloud.this](https://registry.terraform.io/providers/anyscale/anyscale/latest/docs/resources/cloud) | resource |
| [anyscale_clouds.existing](https://registry.terraform.io/providers/anyscale/anyscale/latest/docs/data-sources/clouds) | data source |
| [anyscale_organization.current](https://registry.terraform.io/providers/anyscale/anyscale/latest/docs/data-sources/organization) | data source |

## Inputs

| Name | Description | Type | Default | Required |
| ---- | ----------- | ---- | ------- | :------: |
| <a name="input_anyscale_cloud_name"></a> [anyscale\_cloud\_name](#input\_anyscale\_cloud\_name) | (Required) The name of the Anyscale Cloud to register. It can't be changed later.<br/><br/>If you already registered these resources with the Anyscale CLI, use that cloud's name and also set<br/>`anyscale_cloud_id`. Otherwise Terraform takes over the cloud, or registers a second one if the name is different.<br/><br/>ex:<pre>anyscale_cloud_name = "my-anyscale-cloud"</pre> | `string` | n/a | yes |
| <a name="input_anyscale_google_region"></a> [anyscale\_google\_region](#input\_anyscale\_google\_region) | (Required) Google region to deploy Anyscale resources. | `string` | n/a | yes |
| <a name="input_anyscale_google_zone"></a> [anyscale\_google\_zone](#input\_anyscale\_google\_zone) | (Required) Google zone to deploy Anyscale resources. | `string` | n/a | yes |
| <a name="input_customer_ingress_cidr_ranges"></a> [customer\_ingress\_cidr\_ranges](#input\_customer\_ingress\_cidr\_ranges) | The IPv4 CIDR blocks that allows access Anyscale clusters.<br/>These are added to the firewall and allows port 443 (https) and 22 (ssh) access.<br/>ex: `52.1.1.23/32,10.1.0.0/16'<br/>` | `string` | n/a | yes |
| <a name="input_existing_project_id"></a> [existing\_project\_id](#input\_existing\_project\_id) | (Required) Google project ID to deploy Anyscale resources. | `string` | n/a | yes |
| <a name="input_existing_workload_identity_provider_name"></a> [existing\_workload\_identity\_provider\_name](#input\_existing\_workload\_identity\_provider\_name) | (Required) Existing Workload Identity Provider Name.<br/><br/>The name of an existing Workload Identity Provider that you'd like to use. This can be in a different project.<br/><br/>You can retrieve the name of an existing Workload Identity Provider by running the following command:<pre>gcloud iam workload-identity-pools providers list --location global --workload-identity-pool anyscale-access-pool</pre>ex:<pre>existing_workload_identity_provider_name = "projects/1234567890/locations/global/workloadIdentityPools/anyscale-access-pool/providers/anyscale-access-provider"</pre> | `string` | n/a | yes |
| <a name="input_anyscale_cloud_id"></a> [anyscale\_cloud\_id](#input\_anyscale\_cloud\_id) | (Optional) The ID of the Anyscale Cloud, once it exists.<br/><br/>Set this in two cases:<br/>  - After the first apply, to the `anyscale_cloud_id` output. Applying again labels the resources with the cloud ID.<br/>  - Before the first apply, if the cloud is already registered. Terraform then imports the cloud instead of creating one.<br/><br/>Keep it set afterwards. Every plan then checks that the token can see a cloud with this ID and name.<br/><br/>ex:<pre>anyscale_cloud_id = "cld_1234567890abcdef"</pre> | `string` | `null` | no |
| <a name="input_anyscale_deploy_env"></a> [anyscale\_deploy\_env](#input\_anyscale\_deploy\_env) | (Required) Anyscale deploy environment. Used in resource names and tags. | `string` | `"production"` | no |
| <a name="input_labels"></a> [labels](#input\_labels) | (Optional) A map of labels to all resources that accept labels. | `map(string)` | <pre>{<br/>  "environment": "test",<br/>  "test": true<br/>}</pre> | no |

## Outputs

| Name | Description |
| ---- | ----------- |
| <a name="output_anyscale_cloud_id"></a> [anyscale\_cloud\_id](#output\_anyscale\_cloud\_id) | The ID of the registered Anyscale Cloud. After the first apply, set the anyscale\_cloud\_id variable to this value and apply again. |
| <a name="output_anyscale_cloud_name"></a> [anyscale\_cloud\_name](#output\_anyscale\_cloud\_name) | The name of the registered Anyscale Cloud. |
<!-- END_TF_DOCS -->
