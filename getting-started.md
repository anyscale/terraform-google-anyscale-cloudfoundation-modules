# A Beginner's Guide to Using Terraform with Google Cloud Provider and Anyscale Google Cloudfoundation Module

## Introduction
In this guide, we will walk through setting up and using Terraform with the Google Cloud Provider from your local laptop. We will be using the Anyscale Google Cloudfoundation module found in the Terraform Registry. We will create a basic example based on the anyscale-v2-commonname example, and register it as an Anyscale Cloud with the [Anyscale provider](https://registry.terraform.io/providers/anyscale/anyscale/latest) in the same apply.

The anyscale-v2-commonname example builds the following:
- Project
- Enabling Cloud APIs on the Project
- Cloud Storage Bucket - Standard
- IAM Roles
- VPC with a public subnet and a proxy-only subnet
- VPC Firewall
- FileStore
- The Anyscale Cloud that uses these resources

## Prerequisites
1. A Google Cloud account with billing enabled
2. Terraform installed on your local laptop (version 1.9.0 or later)
   1. You can install terraform on a mac with `brew` via `brew install hashicorp/tap/terraform`. Other [install options](https://developer.hashicorp.com/terraform/tutorials/gcp-get-started/install-cli) are available.
3. Google Cloud SDK (gcloud) installed on your local laptop
   1. You can install gcloud with `brew` via `brew install --cask gcloud-cli`. Other [install options](https://cloud.google.com/sdk/docs/install) are available.
4. Git CLI installed on your local laptop.
5. An Anyscale API token with permission to create clouds. Install the Anyscale CLI, 0.26.125 or newer, with `pip install anyscale --upgrade`, then run `anyscale login`. Or export a token as `ANYSCALE_CLI_TOKEN`. The cloud is created in the organization that the token belongs to.
6. Basic understanding of Terraform and Infrastructure as Code

#### Required Gcloud user permissions
To successfully run the Terraform commands in this guide, your Google Cloud user must have appropriate permissions. The user should have the following roles:
1. **Project Creator** (`roles/resourcemanager.projectCreator`) on the folder: The example creates a new project. Google Cloud makes you the owner of a project you create, which covers the resources in it.
2. **Billing Account User** (`roles/billing.user`) on the billing account: This ties the new project to your Google Billing Account.

**Note**: If you're using a Service Account to run the Terraform commands, make sure it has the required permissions mentioned above. You can follow the same steps to assign roles to the Service Account.

## Steps

### 1. Authenticate with Google Cloud:
Run the following command to sign in both `gcloud` and Terraform with your Google Cloud account:
```
gcloud auth login --update-adc
```

### 2. Clone the Anyscale examples repository:
Clone the Anyscale examples repository to your local laptop to access the example configuration files:
```
git clone https://github.com/anyscale/terraform-google-anyscale-cloudfoundation-modules
```

### 3. Navigate to the example directory:
Navigate to the example directory (anyscale-v2-commonname) within the cloned repository:
```
cd terraform-google-anyscale-cloudfoundation-modules/examples/anyscale-v2-commonname
```

### 4. Initialize Terraform:
Before running Terraform commands, you need to initialize the working directory. Run the following command to download the Google and Anyscale providers:
```
terraform init
```

### 5. Modify the `main.tf` file (optional):
In the `main.tf` file, customize the resources created by the Anyscale module. For example, add `anyscale_filestore_tier = "ENTERPRISE"` to the module block to change the Filestore tier from the default, STANDARD. Check that these ranges fit your network:

- `anyscale_vpc_public_subnet_cidr` - This is the Public Subnet CIDR range you wish to create.
- `anyscale_vpc_proxy_subnet_cidr` - This is the CIDR range of the proxy-only subnet, which load balancers for Anyscale Services use.

### 6. Create a `terraform.tfvars` file:
Create a `terraform.tfvars` file in the example directory to store your project-specific variables. For example:
```
anyscale_cloud_name    = "my-anyscale-cloud"
anyscale_google_region = "us-central1"
anyscale_google_zone   = "us-central1-a"

billing_account_id     = "<your_billing_account_id>"
root_folder_number     = "<your_gcloud_folder_number>"

customer_ingress_cidr_ranges = "203.0.113.10/32"
```

- `anyscale_cloud_name` - This is the name of the Anyscale Cloud. Choose one that no other cloud in your organization uses. You can't change it later.
- `anyscale_google_region` - This is the Google Region to use.
- `anyscale_google_zone` - This is the default zone of the Google provider. A STANDARD Filestore goes in the region's `-b` zone unless you set `anyscale_filestore_location` in the module block.
- `billing_account_id` - This is the Google Billing Account ID.
- `root_folder_number` - This is the number of the Google Cloud folder to create the project in.
- `customer_ingress_cidr_ranges` - These are the CIDR ranges, separated by commas, that can reach your clusters over HTTPS and SSH.

If you already registered these resources with the Anyscale CLI, import that cloud instead of creating one: see the [example's README](examples/anyscale-v2-commonname/README.md#if-you-already-registered-this-cloud-with-the-cli) and the [provider's guide](https://registry.terraform.io/providers/anyscale/anyscale/latest/docs/guides/cloud-resources#importing-an-existing-cloud).

### 7. Validate the configuration:
Before creating resources, you can validate your configuration using the following command:
```
terraform validate
```

### 8. Plan the changes:
Check the planned changes to your infrastructure by running:
```
terraform plan -var-file="terraform.tfvars"
```

### 9. Apply the changes:
If everything looks good, apply the changes to create the resources and register the cloud:
```
terraform apply -var-file="terraform.tfvars"
```
Type 'yes' when prompted to confirm the resource creation.

### 10. Verify the created resources:
Check your Google Cloud Console for the resources, and the Anyscale console for the cloud.

### 11. Set the cloud ID:
Print the ID of the new cloud:
```
terraform output -raw anyscale_cloud_id
```
Add it to `terraform.tfvars`, and keep it set:
```
anyscale_cloud_id = "cld_1234567890abcdef"
```
Then apply again. This adds the ID to the labels of the project, bucket and Filestore instance, and to the descriptions of the two service accounts:
```
terraform apply -var-file="terraform.tfvars"
```

### 12. Clean up resources (optional):
`terraform destroy` deletes the Anyscale Cloud, then everything else Terraform created, including the Google project.

1. Delete the cloud's services, stop its workloads, and back up anything you need from the bucket.
2. To keep the project, add `anyscale_project_deletion_policy = "ABANDON"` to the `google_anyscale_v2_commonname` module block in the example's `main.tf`, then run:
   ```
   terraform apply -var-file="terraform.tfvars"
   ```
   The apply must finish before the destroy. The project then stays in Google Cloud, unmanaged, and can still be billed. The cloud and the other resources are still deleted.
3. Empty the bucket, then destroy. `terraform state show anyscale_cloud.this` shows it as `bucket_name = "gs://<bucket>"`.
   ```
   gcloud storage rm "gs://<bucket>/**"
   terraform destroy -var-file="terraform.tfvars"
   ```
   Type 'yes' when prompted to confirm the resource destruction.
4. Remove `anyscale_cloud_id` from `terraform.tfvars` before you use this configuration again.

## Conclusion
In this guide, we have covered how to set up and use Terraform with the Google Cloud Provider from a local laptop. We used the Anyscale Google Cloudfoundation module to create resources based on the anyscale-v2-commonname example, and the Anyscale provider to register them as an Anyscale Cloud. Now you can create and manage your infrastructure on Google Cloud using Terraform and the Anyscale module.
