<!-- The Terraform Registry puts every image on its own line unless it has this inline style. -->
<p>
  <a href="https://github.com/anyscale/terraform-google-anyscale-cloudfoundation-modules/actions"><img style="display:inline" alt="Build Status" src="https://img.shields.io/github/actions/workflow/status/anyscale/terraform-google-anyscale-cloudfoundation-modules/main.yml?style=for-the-badge"></a>
  <a href="https://github.com/hashicorp/terraform/releases"><img style="display:inline" alt="Terraform Version" src="https://img.shields.io/badge/terraform-1.9.x+%20-623CE4.svg?logo=terraform&amp;style=for-the-badge&amp;labelColor=DDDDDD"></a>
  <a href="https://github.com/opentofu/opentofu/releases"><img style="display:inline" alt="OpenTofu Version" src="https://img.shields.io/badge/opentofu-1.9.0+%20-623CE4.svg?logo=opentofu&amp;logoColor=black&amp;style=for-the-badge&amp;labelColor=DDDDDD"></a>
  <a href="https://github.com/terraform-providers/terraform-provider-google/releases"><img style="display:inline" alt="Google ~&gt; 5.43" src="https://img.shields.io/badge/Google-~%3E%205.43-F8991D.svg?logo=terraform&amp;style=for-the-badge&amp;labelColor=DDDDDD"></a>
  <a href="https://docs.anyscale.com/reference/quickstart-cli"><img style="display:inline" alt="Anyscale CLI" src="https://img.shields.io/badge/anyscale%20cli-0.26.125+-0066FF.svg?style=for-the-badge&amp;labelColor=CCE0FF&amp;logo=data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjAzIiBoZWlnaHQ9IjIwMyIgdmlld0JveD0iMCAwIDIwMyAyMDMiIGZpbGw9Im5vbmUiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyI+CjxwYXRoIGQ9Ik0xNDMuNzg5IDEwNC42NzVMMTE2LjMyMyAxNTIuMjUySDE3MS42MzVDMTczLjY2NiAxNTIuMjUyIDE3NS41NDUgMTUxLjE3IDE3Ni41NyAxNDkuNDA1TDIwMi4zOTUgMTA0LjY3NUgxNDMuNzg5WiIgZmlsbD0iIzAwNjZGRiIvPgo8cGF0aCBkPSJNMjAyLjM5NSA5OC4zMjUzTDE3Ni41NyA1My41OTQ5QzE3NS41NTUgNTEuODI5NiAxNzMuNjc2IDUwLjc0NzYgMTcxLjYzNSA1MC43NDc2SDExNi4zMjNMMTQzLjc4OSA5OC4zMjUzSDIwMi4zOTVaIiBmaWxsPSIjMDA2NkZGIi8+CjxwYXRoIGQ9Ik02MS4zODk0IDUwLjc0NzZIMTE2LjMyMkw4OC42NjYxIDIuODQ3MjZDODcuNjUwNiAxLjA4MTk2IDg1Ljc3MTQgMCA4My43MzA5IDBIMzIuMDgxNkw2MS4zNzk5IDUwLjc0NzZINjEuMzg5NFoiIGZpbGw9IiMwMDY2RkYiLz4KPHBhdGggZD0iTTI2LjU4NjQgMy4xNjk5NUwwLjc2MTc2NCA0Ny45MDA0Qy0wLjI1Mzc1OCA0OS42NjU3IC0wLjI1Mzc1OCA1MS44Mjk2IDAuNzYxNzY0IDUzLjU5NDlMMjguNDE4MSAxMDEuNDk1TDU1Ljg4NDcgNTMuOTE3NkwyNi41ODY0IDMuMTY5OTVaIiBmaWxsPSIjMDA2NkZGIi8+CjxwYXRoIGQ9Ik01NS44OTQyIDE0OS4wNzNMMjguNDI3NiAxMDEuNDk1TDAuNzYxNzY0IDE0OS40MDVDLTAuMjUzNzU4IDE1MS4xNyAtMC4yNTM3NTggMTUzLjMzNCAwLjc2MTc2NCAxNTUuMUwyNi41ODY0IDE5OS44M0w1NS44ODQ3IDE0OS4wODJMNTUuODk0MiAxNDkuMDczWiIgZmlsbD0iIzAwNjZGRiIvPgo8cGF0aCBkPSJNMzIuMDgxNiAyMDNIODMuNzMwOUM4NS43NjE5IDIwMyA4Ny42NDExIDIwMS45MTggODguNjY2MSAyMDAuMTUzTDExNi4zMjIgMTUyLjI1Mkg2MS4zODk0TDMyLjA5MTEgMjAzSDMyLjA4MTZaIiBmaWxsPSIjMDA2NkZGIi8+Cjwvc3ZnPg=="></a>
</p>

# Terraform Modules for Anyscale Cloud Foundations on Google
This repository's [Terraform] modules build the foundational cloud resources needed to run Anyscale in a cloud environment. This module and sub-modules support Google Cloud.

This module requires Terraform v1.9.0 or newer.

**USE AT YOUR OWN RISK**

## Google Cloud Resources

The [Anyscale GCP Deployment Guide](https://docs.anyscale.com/administration/cloud-deployment/deploy-gcp-cloud) details the minimum required resources for deploying Anyscale on GCP. This module builds the resources to support Customer Defined Networking Clouds (diagrammed below) and Direct Networking Clouds.

<img src="https://docs.anyscale.com/assets/images/gcp-customer-defined-networking-dc6762cbc8412dfdeb1a7b41361236cc.png" alt="Customer Defined Networking" width="800"/>

To streamline long-term management and enable customization, we've modularized the resources into the following Terraform sub-modules:

* google-anyscale-cloudapis - This enables the Google Cloud APIs necessary for Anyscale to work
* google-anyscale-cloudstorage - This creates a Cloud Storage bucket, which Anyscale uses to store cluster logs and shared resources.
* google-anyscale-filestore - This builds a FileStore and mount points, which Workspaces use.
* google-anyscale-iam - This creates IAM Service Accounts, policies, and roles. One role for cross-account access from the Anyscale Control Plane, and one for compute/clusters to use.
* google-anyscale-project - This creates a base Google Project
* google-anyscale-vpc - This creates a rudimentary Google VPC
* google-anyscale-vpc-firewall - This creates the required Google VPC Firewall Policy
* google-anyscale-memorystore - This (optional) module creates a Memorystore resource used for Anyscale Services Head Node High Availability. To use, make sure to set `enable_anyscale_memorystore` properly.

These sub-modules can be called from this (the root module) or individually.

### Customization

These modules are designed with best practices in mind, ensuring a secure, efficient, and scalable Anyscale deployment on Google Cloud. Each submodule can be disabled, allowing easy incorporation of custom solutions for specific resources.

If you choose to disable a module, creating and managing that resource shifts to you. This flexibility is ideal if you have existing network setups (e.g., VPCs) or need tailored configurations for Buckets, IAM, Filestore, or other services. The Anyscale GCP Terraform Modules are particularly useful for integrating Anyscale components with pre-existing infrastructure, ensuring a smooth blend between what you already have and need.

## Examples
The examples folder has complete configurations for common use cases. All but `anyscale-v2` register the Anyscale Cloud with the [Anyscale provider](https://registry.terraform.io/providers/anyscale/anyscale/latest), so one `terraform apply` creates the Google Cloud resources and the cloud.

* Anyscale v2
  * [anyscale-v2-commonname](https://github.com/anyscale/terraform-google-anyscale-cloudfoundation-modules/tree/main/examples/anyscale-v2-commonname): Build everything, use a common name for all resources. The [getting started guide](https://github.com/anyscale/terraform-google-anyscale-cloudfoundation-modules/blob/main/getting-started.md) follows this one
  * [anyscale-v2-privatenetwork](https://github.com/anyscale/terraform-google-anyscale-cloudfoundation-modules/tree/main/examples/anyscale-v2-privatenetwork): Build everything but with a private network - includes Memorystore resources
  * [anyscale-v2-existingproject](https://github.com/anyscale/terraform-google-anyscale-cloudfoundation-modules/tree/main/examples/anyscale-v2-existingproject): Build everything except the project
  * [anyscale-v2-kitchensink](https://github.com/anyscale/terraform-google-anyscale-cloudfoundation-modules/tree/main/examples/anyscale-v2-kitchensink): Build everything with as many parameters as possible
  * [anyscale-v2-vpc-existing](https://github.com/anyscale/terraform-google-anyscale-cloudfoundation-modules/tree/main/examples/anyscale-v2-vpc-existing): Use an existing project and VPC, as a private cloud
  * [anyscale-v2-vpc-shared](https://github.com/anyscale/terraform-google-anyscale-cloudfoundation-modules/tree/main/examples/anyscale-v2-vpc-shared): Use an existing project and a VPC shared from a different Google Cloud project
  * [anyscale-v2-existingidentityfederation](https://github.com/anyscale/terraform-google-anyscale-cloudfoundation-modules/tree/main/examples/anyscale-v2-existingidentityfederation): Use an existing project and Workload Identity Federation provider
  * [anyscale-v2-no_filestore](https://github.com/anyscale/terraform-google-anyscale-cloudfoundation-modules/tree/main/examples/anyscale-v2-no_filestore): Build everything except for the Filestore service, use a common name for all resources
  * [anyscale-v2](https://github.com/anyscale/terraform-google-anyscale-cloudfoundation-modules/tree/main/examples/anyscale-v2): Build everything with the fewest parameters, and register the cloud with the Anyscale CLI

Additional examples can be requested via an [issues] ticket.

## Usage

The following is the bare-minimum requirements for executing the module. More detailed examples can be found above.

```hcl
module "google_anyscale_v2" {
  source = "anyscale/anyscale-cloudfoundation-modules/google"

  # Anyscale Organization ID
  anyscale_organization_id = "org_zzz1234567890yyy"

  # Google Cloud Project Variables
  anyscale_project_billing_account = "12345678912"
  anyscale_project_folder_id       = "project_folder_id"

  # CIDR Range for the VPC
  anyscale_vpc_public_subnet_cidr = "172.24.100.0/22"

  # Firewall Ingress CIDR Range (Your Public/Private IP Addresses used to access Anyscale)
  anyscale_vpc_firewall_allow_access_from_cidrs = "10.100.0.0/22"
}
```

### Register the cloud with the Anyscale provider (recommended)

The module builds the Google Cloud resources. To register them as an Anyscale Cloud in the same `terraform apply`, add the [Anyscale provider](https://registry.terraform.io/providers/anyscale/anyscale/latest) to the configuration:

```hcl
terraform {
  required_providers {
    anyscale = {
      source  = "anyscale/anyscale"
      version = ">= 0.52.0"
    }
  }
}

# Reads the API token from ANYSCALE_CLI_TOKEN, or from the file that `anyscale login` writes.
provider "anyscale" {}

resource "anyscale_cloud" "this" {
  name             = "my-anyscale-cloud"
  cloud_provider   = "GCP"
  compute_stack    = "VM"
  region           = "us-central1" # the region your Google provider uses
  is_private_cloud = false

  gcp_config {
    project_id                         = module.google_anyscale_v2.project_id
    provider_name                      = module.google_anyscale_v2.iam_workload_identity_provider_name
    vpc_name                           = module.google_anyscale_v2.vpc_name
    subnet_names                       = [module.google_anyscale_v2.public_subnet_name]
    firewall_policy_names              = [module.google_anyscale_v2.vpc_firewall_policy_name]
    controlplane_service_account_email = module.google_anyscale_v2.iam_anyscale_access_service_acct_email
    dataplane_service_account_email    = module.google_anyscale_v2.iam_anyscale_cluster_node_service_acct_email
  }

  object_storage {
    bucket_name = module.google_anyscale_v2.cloudstorage_bucket_url
  }

  file_storage {
    file_storage_id = module.google_anyscale_v2.filestore_id
    mount_path      = module.google_anyscale_v2.filestore_fileshare_name
    mount_targets   = [{ address = module.google_anyscale_v2.filestore_ip_addresses[0] }]
  }

  # On destroy, Anyscale uses the module's resources to remove load balancers, so they must outlive the cloud.
  depends_on = [module.google_anyscale_v2]
}
```

The token must belong to the organization in `anyscale_organization_id`. `terraform destroy` deletes the cloud, then the Google Cloud resources.

For the complete version, see [anyscale-v2-commonname](https://github.com/anyscale/terraform-google-anyscale-cloudfoundation-modules/tree/main/examples/anyscale-v2-commonname). It takes the organization ID from the token, adds the proxy-only subnet that Anyscale Services uses, and labels the resources with the cloud ID. Its README also covers importing a cloud that you registered with the CLI.

### Cloud Registration Command

If you don't use the Anyscale provider, register the cloud with the Anyscale CLI. Skip this if Terraform registers your cloud. The [anyscale-v2](https://github.com/anyscale/terraform-google-anyscale-cloudfoundation-modules/tree/main/examples/anyscale-v2) example prints the command with your values in its `registration_command` output.

Example Anyscale Cloud registration command for GCP. The last two flags are only for clouds with Memorystore and for private clouds:
```bash
anyscale cloud register --provider gcp \
--name my-anyscale-cloud \
--vpc-name anyscale-tf-test-1 \
--subnet-names anyscale-tf-test-1-subnet-uscentral1 \
--filestore-instance-id anyscale-tf-test-1 \
--filestore-location us-central1-b \
--anyscale-service-account-email anyscale-access@my-project.iam.gserviceaccount.com \
--instance-service-account-email anyscale-cluster@my-project.iam.gserviceaccount.com \
--firewall-policy-names anyscale-tf-test-1-fw \
--cloud-storage-bucket-name anyscale-tf-test-1 \
--region us-central1 \
--project-id my-project \
--provider-name projects/123456789012/locations/global/workloadIdentityPools/anyscale-tf-test-1/providers/private-cloud \
--memorystore-instance-name projects/my-project/locations/us-central1/instances/anyscale-memorystore \
--private-network
```

### Cloud Resource Creation Command

A cloud can have more than one set of resources. With the Anyscale provider, add them with [`anyscale_cloud_resource`](https://registry.terraform.io/providers/anyscale/anyscale/latest/docs/resources/cloud_resource). With the CLI, use the `anyscale_cloud_resource_yaml` output of the `anyscale-v2` example that built the additional resources:

```bash
# Save the YAML output to a file
terraform output -raw anyscale_cloud_resource_yaml > cloud-resource.yaml

# Add the resources to an existing cloud
anyscale cloud resource create --cloud my-anyscale-cloud --file cloud-resource.yaml
```

Example Anyscale Cloud resource YAML for GCP:
```yaml
name: vm-gcp-us-central1
provider: GCP
compute_stack: VM
region: us-central1
networking_mode: PUBLIC
object_storage:
  bucket_name: gs://anyscale-bucket-name
file_storage:
  file_storage_id: projects/my-project/locations/us-central1-a/instances/anyscale-filestore
gcp_config:
  project_id: my-project-id
  vpc_name: anyscale-vpc
  subnet_names:
    - anyscale-vpc-public
  firewall_policy_names:
    - anyscale-firewall-policy
  anyscale_service_account_email: anyscale-access@my-project.iam.gserviceaccount.com
  cluster_service_account_email: anyscale-cluster@my-project.iam.gserviceaccount.com
  provider_name: projects/123456789012/locations/global/workloadIdentityPools/anyscale-pool/providers/anyscale-provider
```

## Reporting Issues

We use GitHub [Issues] to track community reported issues and missing features.

## Notes

#### Memorystore Module notes

When registering a cloud with Memorystore, please take note that Ray GCS supports a single shard across multiple Redis nodes, but NOT multiple shards.

## Known Issues/Untested Features
None

<!-- BEGIN_TF_DOCS -->
## Requirements

| Name | Version |
| ---- | ------- |
| <a name="requirement_terraform"></a> [terraform](#requirement\_terraform) | >= 1.9.0 |
| <a name="requirement_google"></a> [google](#requirement\_google) | ~> 5.43 |
| <a name="requirement_random"></a> [random](#requirement\_random) | ~> 3.0 |

## Providers

| Name | Version |
| ---- | ------- |
| <a name="provider_google"></a> [google](#provider\_google) | ~> 5.43 |
| <a name="provider_random"></a> [random](#provider\_random) | ~> 3.0 |

## Modules

| Name | Source | Version |
| ---- | ------ | ------- |
| <a name="module_google_anyscale_cloudapis"></a> [google\_anyscale\_cloudapis](#module\_google\_anyscale\_cloudapis) | ./modules/google-anyscale-cloudapis | n/a |
| <a name="module_google_anyscale_cloudstorage"></a> [google\_anyscale\_cloudstorage](#module\_google\_anyscale\_cloudstorage) | ./modules/google-anyscale-cloudstorage | n/a |
| <a name="module_google_anyscale_filestore"></a> [google\_anyscale\_filestore](#module\_google\_anyscale\_filestore) | ./modules/google-anyscale-filestore | n/a |
| <a name="module_google_anyscale_iam"></a> [google\_anyscale\_iam](#module\_google\_anyscale\_iam) | ./modules/google-anyscale-iam | n/a |
| <a name="module_google_anyscale_loggingsink"></a> [google\_anyscale\_loggingsink](#module\_google\_anyscale\_loggingsink) | ./modules/google-anyscale-loggingsink | n/a |
| <a name="module_google_anyscale_memorystore"></a> [google\_anyscale\_memorystore](#module\_google\_anyscale\_memorystore) | ./modules/google-anyscale-memorystore | n/a |
| <a name="module_google_anyscale_project"></a> [google\_anyscale\_project](#module\_google\_anyscale\_project) | ./modules/google-anyscale-project | n/a |
| <a name="module_google_anyscale_vpc"></a> [google\_anyscale\_vpc](#module\_google\_anyscale\_vpc) | ./modules/google-anyscale-vpc | n/a |
| <a name="module_google_anyscale_vpc_firewall_policy"></a> [google\_anyscale\_vpc\_firewall\_policy](#module\_google\_anyscale\_vpc\_firewall\_policy) | ./modules/google-anyscale-vpc-firewall | n/a |

## Resources

| Name | Type |
| ---- | ---- |
| [random_id.common_name](https://registry.terraform.io/providers/hashicorp/random/latest/docs/resources/id) | resource |
| [google_client_config.current](https://registry.terraform.io/providers/hashicorp/google/latest/docs/data-sources/client_config) | data source |
| [google_compute_subnetwork.existing_vpc_subnet](https://registry.terraform.io/providers/hashicorp/google/latest/docs/data-sources/compute_subnetwork) | data source |
| [google_compute_subnetwork.shared_vpc_subnet](https://registry.terraform.io/providers/hashicorp/google/latest/docs/data-sources/compute_subnetwork) | data source |

## Inputs

| Name | Description | Type | Default | Required |
| ---- | ----------- | ---- | ------- | :------: |
| <a name="input_anyscale_organization_id"></a> [anyscale\_organization\_id](#input\_anyscale\_organization\_id) | (Required) Anyscale Organization ID.<br/>This is the ID of the Anyscale Organization. This is not the same as the GCP Organization ID.<br/>The Organization ID will be used to lock down the cross account access from Anyscale.<br/>You can find the Anyscale Organization ID by going to the Anyscale UI while logged in as an Organization Owner,<br/>and clicking on you're username, then clicking on Organization.<br/>This is required. | `string` | n/a | yes |
| <a name="input_allow_ssh_from_google_ui"></a> [allow\_ssh\_from\_google\_ui](#input\_allow\_ssh\_from\_google\_ui) | (Optional) Determines if SSH access is allowed from the Google UI.<br/><br/>ex:<pre>allow_ssh_from_google_ui = true</pre> | `bool` | `false` | no |
| <a name="input_anyscale_access_role_description"></a> [anyscale\_access\_role\_description](#input\_anyscale\_access\_role\_description) | (Optional) The description of the Anyscale IAM access role.<br/><br/>ex:<pre>anyscale_access_role_description = "Anyscale Cross Account Access"</pre> | `string` | `"Anyscale Cross Account Access Role"` | no |
| <a name="input_anyscale_bucket_cors_rules"></a> [anyscale\_bucket\_cors\_rules](#input\_anyscale\_bucket\_cors\_rules) | (Optional) List of CORS rules to configure.<br/><br/>Format is the same as described in provider documentation https://www.terraform.io/docs/providers/google/r/storage_bucket.html#cors except max\_age\_seconds should be a number.<br/><br/>ex:<pre>anyscale_bucket_cors_rules = [<br/>  {<br/>    origins          = ["https://*.anyscale.com"]<br/>    methods          = ["GET", "HEAD, "PUT", "POST", "DELETE"]<br/>    response_headers = ["*"]<br/>    max_age_seconds  = 3600<br/>  }<br/>]</pre> | <pre>set(object({<br/>    # Object with keys:<br/>    # - origins - (Required) List of values, with wildcards, of the Origin header in the request that an incoming OPTIONS request will be matched against.<br/>    # - methods - (Required) Lilst of values, with wildcards, of the Access-Control-Request-Method header in the request that an incoming OPTIONS request will be matched against.<br/>    # - response_headers - (Required) List of values, with wildcards, of the Access-Control-Request-Headers header in the request that an incoming OPTIONS request will be matched against.<br/>    # - max_age_seconds - (Optional) The value, in seconds, to return in the Access-Control-Max-Age header used in preflight responses.<br/>    origins          = list(string)<br/>    methods          = list(string)<br/>    response_headers = list(string)<br/>    max_age_seconds  = number<br/>  }))</pre> | <pre>[<br/>  {<br/>    "max_age_seconds": 3600,<br/>    "methods": [<br/>      "GET",<br/>      "POST",<br/>      "PUT",<br/>      "HEAD",<br/>      "DELETE"<br/>    ],<br/>    "origins": [<br/>      "https://*.anyscale.com"<br/>    ],<br/>    "response_headers": [<br/>      "*"<br/>    ]<br/>  }<br/>]</pre> | no |
| <a name="input_anyscale_bucket_force_destroy"></a> [anyscale\_bucket\_force\_destroy](#input\_anyscale\_bucket\_force\_destroy) | (Optional) Bucket force destroy.<br/><br/>Determines if objects in the bucket are deleted when the bucket is destroyed.<br/>If set to true and the bucket is destroyed, objects are not recoverable.<br/><br/>Note: With the default of `false`, you need to empty the bucket before `terraform destroy` can complete successfully.<br/><br/>ex:<pre>anyscale_bucket_force_destroy = true</pre> | `bool` | `false` | no |
| <a name="input_anyscale_bucket_lifecycle_rules"></a> [anyscale\_bucket\_lifecycle\_rules](#input\_anyscale\_bucket\_lifecycle\_rules) | (Optional) List of lifecycle rules to configure.<br/><br/>Format is the same as described in the [GCP provider documentation](https://www.terraform.io/docs/providers/google/r/storage_bucket.html#lifecycle_rule) except `condition.matches_storage_class` should be a comma delimited string.<br/><br/>`condition.send_age_if_zero` defaults to `"true"`, which keeps the Google provider 5.x behavior: `age = 0` is sent, even when `age` is omitted. Set it to `"false"` to leave out a zero age. Keep `"true"` when `age = 0` is the rule's only condition; otherwise the API rejects the rule.<br/><br/>ex:<pre>anyscale_bucket_lifecycle_rules = [<br/>  {<br/>    action = {<br/>      type          = "Delete"<br/>      storage_class = "MULTI_REGIONAL"<br/>    }<br/>    condition = {<br/>      age = 30<br/>    }<br/>  }<br/>]</pre> | <pre>set(object({<br/>    # Object with keys:<br/>    # - type - The type of the action of this Lifecycle Rule. Supported values: Delete and SetStorageClass.<br/>    # - storage_class - (Required if action type is SetStorageClass) The target Storage Class of objects affected by this Lifecycle Rule.<br/>    action = map(string)<br/><br/>    # Object with keys:<br/>    # - age - (Optional) Minimum age of an object in days to satisfy this condition.<br/>    # - send_age_if_zero - (Optional) "true" (the default) or "false". Keep it "true" when `age = 0` is the rule's only condition.<br/>    # - created_before - (Optional) Creation date of an object in RFC 3339 (e.g. 2017-06-13) to satisfy this condition.<br/>    # - with_state - (Optional) Match to live and/or archived objects. Supported values include: "LIVE", "ARCHIVED", "ANY".<br/>    # - matches_storage_class - (Optional) Comma delimited string for storage class of objects to satisfy this condition. Supported values include: MULTI_REGIONAL, REGIONAL, NEARLINE, COLDLINE, STANDARD, DURABLE_REDUCED_AVAILABILITY.<br/>    # - matches_prefix - (Optional) One or more matching name prefixes to satisfy this condition.<br/>    # - matches_suffix - (Optional) One or more matching name suffixes to satisfy this condition.<br/>    # - num_newer_versions - (Optional) Relevant only for versioned objects. The number of newer versions of an object to satisfy this condition.<br/>    # - custom_time_before - (Optional) A date in the RFC 3339 format YYYY-MM-DD. This condition is satisfied when the customTime metadata for the object is set to an earlier date than the date used in this lifecycle condition.<br/>    # - days_since_custom_time - (Optional) The number of days from the Custom-Time metadata attribute after which this condition becomes true.<br/>    # - days_since_noncurrent_time - (Optional) Relevant only for versioned objects. Number of days elapsed since the noncurrent timestamp of an object.<br/>    # - noncurrent_time_before - (Optional) Relevant only for versioned objects. The date in RFC 3339 (e.g. 2017-06-13) when the object became nonconcurrent.<br/>    condition = map(string)<br/>  }))</pre> | `[]` | no |
| <a name="input_anyscale_bucket_location"></a> [anyscale\_bucket\_location](#input\_anyscale\_bucket\_location) | (Optional) The location of the bucket.<br/><br/>ex:<pre>anyscale_bucket_location = "US"</pre> | `string` | `"US"` | no |
| <a name="input_anyscale_bucket_name"></a> [anyscale\_bucket\_name](#input\_anyscale\_bucket\_name) | (Optional - forces new resource) Cloudstorage bucket name.<br/><br/>The name of the bucket used to store Anyscale related logs and other shared resources.<br/>- If left `null`, will default to `anyscale_bucket_prefix`.<br/>- If provided, overrides the `anyscale_bucket_prefix` variable.<br/><br/>ex:<pre>anyscale_bucket_name = "anyscale-bucket"</pre> | `string` | `null` | no |
| <a name="input_anyscale_bucket_prefix"></a> [anyscale\_bucket\_prefix](#input\_anyscale\_bucket\_prefix) | (Optional - forces new resource) Cloudstorage bucket name prefix.<br/><br/>Creates a unique bucket name beginning with the specified prefix.<br/>- If `anyscale_bucket_name` is provided, it will override this variable.<br/>- The variable `common_prefix` is a fall-back prefix if this is not provided.<br/>- Default is `null` but is set to `anyscale-` in a local variable.<br/><br/>ex:<pre>anyscale_bucket_prefix = "anyscale-bucket-"</pre> | `string` | `null` | no |
| <a name="input_anyscale_bucket_storage_class"></a> [anyscale\_bucket\_storage\_class](#input\_anyscale\_bucket\_storage\_class) | (Optional) Bucket storage class.<br/><br/>Must be one of: STANDARD, MULTI\_REGIONAL, REGIONAL, NEARLINE, COLDLINE, ARCHIVE<br/><br/>ex:<pre>anyscale_bucket_storage_class = "STANDARD"</pre> | `string` | `"STANDARD"` | no |
| <a name="input_anyscale_cloud_id"></a> [anyscale\_cloud\_id](#input\_anyscale\_cloud\_id) | (Optional) Anyscale Cloud ID.<br/><br/>This is the ID of the Anyscale Cloud. This is not the same as the GCP Project ID. Used in labels.<br/><br/>ex:<pre>anyscale_cloud_id = "cld_1234567890"</pre> | `string` | `null` | no |
| <a name="input_anyscale_cluster_node_service_acct_description"></a> [anyscale\_cluster\_node\_service\_acct\_description](#input\_anyscale\_cluster\_node\_service\_acct\_description) | (Optional) The description of the IAM role that will be created for Anyscale access.<br/><br/>ex:<pre>anyscale_cluster_node_service_acct_description = "Anyscale Cluster Node"</pre> | `string` | `null` | no |
| <a name="input_anyscale_cluster_node_service_acct_name"></a> [anyscale\_cluster\_node\_service\_acct\_name](#input\_anyscale\_cluster\_node\_service\_acct\_name) | (Optional - forces new resource) IAM Cluster Node Role Name<br/><br/>The name of the IAM role that will be created for Anyscale cluster nodes.<br/>- If left `null`, will default to anyscale\_cluster\_node\_service\_acct\_name\_prefix.<br/>- If provided, overrides the anyscale\_cluster\_node\_service\_acct\_name\_prefix variable.<br/>- It needs to be > 4 chars and < 28 chars.<br/><br/>ex:<pre>anyscale_cluster_node_service_acct_name = "anyscale-cluster-node"</pre> | `string` | `null` | no |
| <a name="input_anyscale_cluster_node_service_acct_name_prefix"></a> [anyscale\_cluster\_node\_service\_acct\_name\_prefix](#input\_anyscale\_cluster\_node\_service\_acct\_name\_prefix) | (Optional - forces new resource) IAM Cluster Node Role Name Prefix<br/><br/>Creates a unique IAM role name beginning with the specified prefix.<br/>- If `anyscale_cluster_node_service_acct_name` is provided, it will override this variable.<br/>- The variable `common_prefix` is a fall-back prefix if this is not provided.<br/>- Default is `null` but is set to `anyscale-cluster-` in a local variable.<br/>- It needs to be > 4 chars and < 20 chars.<br/><br/>ex:<pre>anyscale_cluster_node_service_acct_name_prefix = "anyscale-cluster-"</pre> | `string` | `null` | no |
| <a name="input_anyscale_deploy_env"></a> [anyscale\_deploy\_env](#input\_anyscale\_deploy\_env) | (Optional) Anyscale deploy environment.<br/><br/>Used in resource names and tags.<br/><br/>ex:<pre>anyscale_deploy_env = "production"</pre> | `string` | `"production"` | no |
| <a name="input_anyscale_filestore_capacity_gb"></a> [anyscale\_filestore\_capacity\_gb](#input\_anyscale\_filestore\_capacity\_gb) | (Optional) The capacity of the fileshare in GB.<br/>This must be at least 1024 GiB for the standard or enterprise tiers, or 2560 GiB for the premium tier.<br/>Default is `1024`. | `number` | `1024` | no |
| <a name="input_anyscale_filestore_description"></a> [anyscale\_filestore\_description](#input\_anyscale\_filestore\_description) | (Optional) The description of the filestore instance.<br/><br/>ex:<pre>anyscale_filestore_description = "Anyscale Filestore Instance"</pre> | `string` | `"Anyscale Filestore Instance"` | no |
| <a name="input_anyscale_filestore_fileshare_name"></a> [anyscale\_filestore\_fileshare\_name](#input\_anyscale\_filestore\_fileshare\_name) | (Optional - forces new resource) Filestore fileshare name.<br/><br/>The name of the fileshare to create.<br/>- If left `null`, will default to `common_name`.<br/>- If `common_name` is null or over 16 chars, will default to `anyscale`.<br/>- Must start with a letter, followed by letters, numbers, or underscores, and cannot end with an underscore.<br/>- Can not be longer than 16 characters.<br/><br/>ex:<pre>anyscale_filestore_fileshare_name = "anyscale-fileshare"</pre> | `string` | `null` | no |
| <a name="input_anyscale_filestore_labels"></a> [anyscale\_filestore\_labels](#input\_anyscale\_filestore\_labels) | (Optional) Filestore Labels<br/><br/>A map of labels to be added to the Filestore instance.<br/>Duplicate labels in `labels` will be overwritten by labels in `anyscale_filestore_labels`.<br/><br/>ex:<pre>anyscale_filestore_labels = {<br/>  application = "Anyscale",<br/>  environment = "prod"<br/>}</pre> | `map(string)` | `{}` | no |
| <a name="input_anyscale_filestore_location"></a> [anyscale\_filestore\_location](#input\_anyscale\_filestore\_location) | (Optional) The name of the location region in which the filestore resource will be created.<br/><br/>This can be a region for `ENTERPRISE` tier instances.<br/>If it is not provided, the region for the VPC network will be used<br/>If a VPC network was not created, provider region is used.<br/><br/>ex:<pre>anyscale_filestore_location = "us-central1"</pre> | `string` | `null` | no |
| <a name="input_anyscale_filestore_name"></a> [anyscale\_filestore\_name](#input\_anyscale\_filestore\_name) | (Optional - forces new resource) Filestore instance name.<br/><br/>The name of the filestore instance used to store Anyscale related logs and other shared resources.<br/>- If left `null`, will default to `anyscale_filestore_name_prefix`.<br/>- If provided, overrides the `anyscale_filestore_name_prefix` variable.<br/><br/>ex:<pre>anyscale_filestore_name = "anyscale-filestore"</pre> | `string` | `null` | no |
| <a name="input_anyscale_filestore_name_prefix"></a> [anyscale\_filestore\_name\_prefix](#input\_anyscale\_filestore\_name\_prefix) | (Optional - forces new resource) Filestore instance name prefix.<br/><br/>Creates a unique filestore instance name beginning with the specified prefix.<br/>- If `anyscale_filestore_name` is provided, it will override this variable.<br/>- The variable `common_prefix` is a fall-back prefix if this is not provided.<br/>- Default is `null` but is set to `anyscale-` in a local variable.<br/><br/>ex:<pre>anyscale_filestore_name_prefix = "anyscale-filestore-"</pre> | `string` | `null` | no |
| <a name="input_anyscale_filestore_network_conect_mode"></a> [anyscale\_filestore\_network\_conect\_mode](#input\_anyscale\_filestore\_network\_conect\_mode) | (Optional) The network connect mode of the filestore instance.<br/><br/>Must be one of `DIRECT_PEERING` or `PRIVATE_SERVICE_ACCESS`. If using a Shared VPC, this must be set to `PRIVATE_SERVICE_ACCESS`.<br/><br/>ex:<pre>anyscale_filestore_network_conect_mode = "DIRECT_PEERING"</pre> | `string` | `"DIRECT_PEERING"` | no |
| <a name="input_anyscale_filestore_tier"></a> [anyscale\_filestore\_tier](#input\_anyscale\_filestore\_tier) | (Optional) The tier of the filestore to create.<br/><br/>Supported values include `STANDARD`, `PREMIUM`, `BASIC_HDD`, `BASIC_SSD`, `HIGH_SCALE_SSD`, `ENTERPRISE`, `ZONAL`, and `REGIONAL`.<br/><br/>ex:<pre>anyscale_filestore_tier = "STANDARD"</pre> | `string` | `"STANDARD"` | no |
| <a name="input_anyscale_iam_access_role_id"></a> [anyscale\_iam\_access\_role\_id](#input\_anyscale\_iam\_access\_role\_id) | (Optional, forces creation of new resource) The ID of the Anyscale IAM access role.<br/><br/>Overrides `anyscale_iam_access_role_id_prefix`.<br/><br/>ex:<pre>anyscale_iam_access_role_id = "anyscale_access_role"</pre> | `string` | `null` | no |
| <a name="input_anyscale_iam_access_role_id_prefix"></a> [anyscale\_iam\_access\_role\_id\_prefix](#input\_anyscale\_iam\_access\_role\_id\_prefix) | (Optional, forces creation of new resource) The prefix of the Anyscale IAM access role.<br/><br/>If `anyscale_iam_access_role_id` is provided, it will override this variable.<br/>If set to `null`, the prefix will be set to \"anyscale\_\" in a local variable.<br/><br/>ex:<pre>anyscale_iam_access_role_id_prefix = "anyscale_crossacct_role_"</pre> | `string` | `"anyscale_crossacct_role_"` | no |
| <a name="input_anyscale_iam_access_service_acct_description"></a> [anyscale\_iam\_access\_service\_acct\_description](#input\_anyscale\_iam\_access\_service\_acct\_description) | (Optional) The description of the IAM role that will be created for Anyscale access.<br/><br/>ex:<pre>anyscale_iam_access_service_acct_description = "Anyscale Cross Account Access"</pre> | `string` | `null` | no |
| <a name="input_anyscale_iam_access_service_acct_name"></a> [anyscale\_iam\_access\_service\_acct\_name](#input\_anyscale\_iam\_access\_service\_acct\_name) | (Optional - forces new resource) IAM Access Service Account Name<br/><br/>The name of the IAM role that will be created for Anyscale access.<br/>- If left `null`, will default to `anyscale_iam_access_service_acct_name_prefix`.<br/>- If provided, overrides the `anyscale_iam_access_service_acct_name_prefix` variable.<br/>- It needs to be > 4 chars and < 28 chars.<br/><br/>ex:<pre>anyscale_iam_access_service_acct_name = "anyscale-crossacct-access"</pre> | `string` | `null` | no |
| <a name="input_anyscale_iam_access_service_acct_name_prefix"></a> [anyscale\_iam\_access\_service\_acct\_name\_prefix](#input\_anyscale\_iam\_access\_service\_acct\_name\_prefix) | (Optional - forces new resource) IAM Access Role Name Prefix<br/><br/>Creates a unique IAM Service Account name beginning with the specified prefix.<br/>- If `anyscale_iam_access_service_acct_name` is provided, it will override this variable.<br/>- The variable `common_prefix` is a fall-back prefix if this is not provided.<br/>- Default is `null` but is set to `anyscale-crossacct-` in a local variable.<br/>- It needs to be > 4 chars and < 20 chars.<br/><br/>ex:<pre>anyscale_iam_access_service_acct_name_prefix = "anyscale-crossacct-"</pre> | `string` | `null` | no |
| <a name="input_anyscale_loggingsink_filter"></a> [anyscale\_loggingsink\_filter](#input\_anyscale\_loggingsink\_filter) | (Optional) The filter for the `_Default` Log Sink. Only log entries that match it are routed to the sink's destination. Only applies when `enable_anyscale_loggingsink` is true.<br/><br/>The default is Google's built-in filter for this sink. It keeps Admin Activity, System Event, and Access Transparency audit logs out of `_Default`; Google already stores them in the `_Required` bucket, and a second copy in `_Default` can raise costs. Other audit logs, such as Data Access, still go to `_Default`.<br/><br/>- A custom filter replaces the default. Include the default's text to keep those audit logs out.<br/>- Applying replaces whatever filter the sink has now, so some log entries can start arriving and others can stop. That filter can differ from the default even if nobody edited it, for example where the organization or folder sets its own. To keep it, put it in this variable before you apply. The first plan shows only a new sink, not the filter it replaces.<br/>- `null` uses the default.<br/>- `""` removes the filter, so everything the exclusion filter doesn't match is routed. The first apply on a new install leaves the sink's current filter in place, built-in or custom. If there is one, the next plan shows its removal and a second apply removes it.<br/><br/>ex:<pre>hcl<br/>anyscale_loggingsink_filter = "severity>=ERROR"</pre> | `string` | `"NOT LOG_ID(\"cloudaudit.googleapis.com/activity\") AND NOT LOG_ID(\"externalaudit.googleapis.com/activity\") AND NOT LOG_ID(\"cloudaudit.googleapis.com/system_event\") AND NOT LOG_ID(\"externalaudit.googleapis.com/system_event\") AND NOT LOG_ID(\"cloudaudit.googleapis.com/access_transparency\") AND NOT LOG_ID(\"externalaudit.googleapis.com/access_transparency\")"` | no |
| <a name="input_anyscale_memorystore_display_name"></a> [anyscale\_memorystore\_display\_name](#input\_anyscale\_memorystore\_display\_name) | (Optional) Memorystore Display Name<br/><br/>The display name of the Memorystore instance used for Anyscale Services Head Node HA.<br/>Must start with a lowercase letter followed by up to 62 lowercase letters, numbers, or hyphens, and cannot end with a hyphen.<br/><br/>ex:<pre>anyscale_memorystore_display_name = "Anyscale Memorystore"</pre> | `string` | `null` | no |
| <a name="input_anyscale_memorystore_labels"></a> [anyscale\_memorystore\_labels](#input\_anyscale\_memorystore\_labels) | (Optional) Memorystore Labels<br/><br/>A map of labels to be added to the Memorystore instance.<br/>Duplicate labels in `labels` will be overwritten by labels in `anyscale_memorystore_labels`.<br/><br/>ex:<pre>anyscale_memorystore_labels = {<br/>  application = "Anyscale",<br/>  environment = "prod"<br/>}</pre> | `map(string)` | `{}` | no |
| <a name="input_anyscale_memorystore_name"></a> [anyscale\_memorystore\_name](#input\_anyscale\_memorystore\_name) | (Optional - forces new resource) Memorystore Name<br/><br/>The name of the Memorystore instance used for Anyscale Services Head Node HA.<br/><br/>If left `null`, will default to `anyscale_memorystore_name_prefix`.<br/>If provided, overrides the `anyscale_memorystore_name_prefix` variable.<br/><br/>ex:<pre>anyscale_memorystore_name = "anyscale-memorystore"</pre> | `string` | `null` | no |
| <a name="input_anyscale_memorystore_name_prefix"></a> [anyscale\_memorystore\_name\_prefix](#input\_anyscale\_memorystore\_name\_prefix) | (Optional - forces new resource) Memorystore Name Prefix<br/><br/>Creates a unique Memorystore instance name beginning with the specified prefix.<br/>If `anyscale_memorystore_name` is provided, it will override this variable.<br/><br/>Because it is the prefix, it can end in a hyphen as it will have a random suffix appended to it.<br/>The variable `common_prefix` is a fall-back prefix if this is not provided.<br/><br/>ex:<pre>anyscale_memorystore_name_prefix = "anyscale-memorystore"</pre> | `string` | `null` | no |
| <a name="input_anyscale_project_billing_account"></a> [anyscale\_project\_billing\_account](#input\_anyscale\_project\_billing\_account) | (Optional) Google Billing Account ID.<br/><br/>This is required if creating a new project.<br/><br/>ex:<pre>anyscale_project_billing_account = "123456-123456-123456"</pre> | `string` | `null` | no |
| <a name="input_anyscale_project_deletion_policy"></a> [anyscale\_project\_deletion\_policy](#input\_anyscale\_project\_deletion\_policy) | (Optional) The deletion policy for the Google Project created by this module.<br/><br/>- `DELETE` deletes the project on `terraform destroy` or when a change replaces it.<br/>- `ABANDON` removes the project from Terraform state without deleting it, on `terraform destroy` and on a replacement. The old project stays in Google Cloud, unmanaged, and can still be billed.<br/>- `PREVENT` makes Terraform return an error instead of deleting the project. The error comes during the apply or destroy, not in the plan, so other resources may already be deleted by then.<br/><br/>Terraform uses the policy saved in state by the last apply. To change it, apply the new policy on its own before a `terraform destroy` or a change that replaces the project.<br/><br/>This has no effect on a project that already existed when `existing_project_id` is set. If this module already manages a project and you switch to `existing_project_id`, Terraform removes the managed project according to the policy saved in state.<br/><br/>Default is `DELETE`.<br/><br/>ex:<pre>anyscale_project_deletion_policy = "ABANDON"</pre> | `string` | `"DELETE"` | no |
| <a name="input_anyscale_project_folder_id"></a> [anyscale\_project\_folder\_id](#input\_anyscale\_project\_folder\_id) | (Optional) The ID of a Google Cloud Folder.<br/><br/>Conflicts with `anyscale_project_organization_id`. If `anyscale_project_folder_id` is provided, it will be used and `anyscale_project_organization_id` will be ignored.<br/><br/>Changing this forces the project to be migrated to the newly specified folder.<br/><br/>ex:<pre>anyscale_project_folder_id = "1234567890"</pre> | `string` | `null` | no |
| <a name="input_anyscale_project_labels"></a> [anyscale\_project\_labels](#input\_anyscale\_project\_labels) | (Optional) Project labels.<br/><br/>A map of labels to be added to the Anyscale Project.<br/><br/>ex:<pre>anyscale_project_labels = {<br/>  application = "Anyscale",<br/>  environment = "prod"<br/>}</pre>Default is an empty map. | `map(string)` | `{}` | no |
| <a name="input_anyscale_project_name"></a> [anyscale\_project\_name](#input\_anyscale\_project\_name) | (Optional) Google Project name.<br/><br/>Google Project Name to create.<br/><br/>ex:<pre>anyscale_project_name = "anyscale-project"</pre> | `string` | `null` | no |
| <a name="input_anyscale_project_name_prefix"></a> [anyscale\_project\_name\_prefix](#input\_anyscale\_project\_name\_prefix) | (Optional) The name prefix for the project.<br/><br/>If `anyscale_project_name` is provided, it will override this variable.<br/>The variable `common_prefix` is a fall-back prefix if this is not provided.<br/><br/>Default is `null` but is set to `anyscale-project-` in a local variable.<br/><br/>ex:<pre>anyscale_project_name_prefix = "anyscale-project-"</pre> | `string` | `null` | no |
| <a name="input_anyscale_project_organization_id"></a> [anyscale\_project\_organization\_id](#input\_anyscale\_project\_organization\_id) | (Optional) Google Cloud Organization ID.<br/><br/>Conflicts with `anyscale_project_folder_id`. If `anyscale_project_folder_id` is provided, it will be used and `organization_id` will be ignored.<br/><br/>Changing this forces the project to be migrated to the newly specified organization.<br/><br/>ex:<pre>anyscale_project_organization_id = "1234567890"</pre> | `string` | `null` | no |
| <a name="input_anyscale_vpc_create_natgw"></a> [anyscale\_vpc\_create\_natgw](#input\_anyscale\_vpc\_create\_natgw) | (Optional) Determines if a NAT Gateway is created.<br/><br/>`anyscale_vpc_private_subnet_cidr` must also be specified for this resource to be created.<br/><br/>ex:<pre>anyscale_vpc_create_natgw = true</pre> | `bool` | `true` | no |
| <a name="input_anyscale_vpc_description"></a> [anyscale\_vpc\_description](#input\_anyscale\_vpc\_description) | (Optional) The description of the VPC.<br/><br/>ex:<pre>anyscale_vpc_description = "Anyscale VPC"</pre> | `string` | `"VPC for Anyscale Resources"` | no |
| <a name="input_anyscale_vpc_firewall_allow_access_from_cidrs"></a> [anyscale\_vpc\_firewall\_allow\_access\_from\_cidrs](#input\_anyscale\_vpc\_firewall\_allow\_access\_from\_cidrs) | (Optional) Comma delimited string of IPv4 CIDRs<br/><br/>CIDR ranges to allow access to Anyscale resources. This should be the list of CIDR ranges that have access to the clusters. Public or private IPs are supported.<br/>HTTPS ports will be opened to these CIDR ranges. SSH is controlled by `security_group_enable_ssh_access`.<br/><br/>ex:<pre>anyscale_vpc_firewall_allow_access_from_cidrs = "10.0.1.0/24,24.1.24.24/32"</pre> | `string` | `null` | no |
| <a name="input_anyscale_vpc_firewall_policy_description"></a> [anyscale\_vpc\_firewall\_policy\_description](#input\_anyscale\_vpc\_firewall\_policy\_description) | (Optional) The description of the Anyscale VPC Firewall Policy.<br/><br/>ex:<pre>anyscale_vpc_firewall_policy_description = "Anyscale VPC Firewall Policy"</pre> | `string` | `"Anyscale VPC Firewall Policy"` | no |
| <a name="input_anyscale_vpc_firewall_policy_name"></a> [anyscale\_vpc\_firewall\_policy\_name](#input\_anyscale\_vpc\_firewall\_policy\_name) | (Optional) The name of the Anyscale VPC Firewall Policy.<br/><br/>ex:<pre>anyscale_vpc_firewall_policy_name = "anyscale-vpc-firewall-policy"</pre> | `string` | `null` | no |
| <a name="input_anyscale_vpc_name"></a> [anyscale\_vpc\_name](#input\_anyscale\_vpc\_name) | (Optional) VPC name.<br/><br/>The name of the VPC to create.<br/>- If left `null`, will default to `anyscale_vpc_name_prefix`.<br/>- If provided, overrides the `anyscale_vpc_name_prefix` variable.<br/><br/>ex:<pre>anyscale_vpc_name = "anyscale-vpc"</pre> | `string` | `null` | no |
| <a name="input_anyscale_vpc_name_prefix"></a> [anyscale\_vpc\_name\_prefix](#input\_anyscale\_vpc\_name\_prefix) | (Optional) The prefix of the VPC name.<br/><br/>Creates a unique VPC name beginning with the specified prefix.<br/>- If `anyscale_vpc_name` is provided, it will override this variable.<br/>- The variable `common_prefix` is a fall-back prefix if this is not provided.<br/>- Default is `null` but is set to `anyscale-vpc-` in a local variable.<br/><br/>ex:<pre>anyscale_vpc_name_prefix = "anyscale-vpc-"</pre> | `string` | `null` | no |
| <a name="input_anyscale_vpc_nat_enable_dynamic_port_allocation"></a> [anyscale\_vpc\_nat\_enable\_dynamic\_port\_allocation](#input\_anyscale\_vpc\_nat\_enable\_dynamic\_port\_allocation) | (Optional) Determines if the NAT allocates ports to each VM dynamically. Only applies when the module creates the NAT gateway (a new VPC with `anyscale_vpc_private_subnet_cidr` set).<br/><br/>- New connections may time out while additional ports are allocated to a VM, which can impact cluster startup.<br/>- Consider increasing `anyscale_vpc_nat_min_ports_per_vm` when enabling dynamic port allocation.<br/>- Disabling dynamic port allocation will break existing NAT connections.<br/><br/>ex:<pre>anyscale_vpc_nat_enable_dynamic_port_allocation = true</pre> | `bool` | `false` | no |
| <a name="input_anyscale_vpc_nat_max_ports_per_vm"></a> [anyscale\_vpc\_nat\_max\_ports\_per\_vm](#input\_anyscale\_vpc\_nat\_max\_ports\_per\_vm) | (Optional) Maximum number of NAT ports allocated to each VM. Only applies when the module creates the NAT gateway (a new VPC with `anyscale_vpc_private_subnet_cidr` set).<br/><br/>- When dynamic port allocation is enabled, the value must be a power of two between 64 and 65536 and greater than `anyscale_vpc_nat_min_ports_per_vm`.<br/>- Decreasing this value will break existing NAT connections.<br/><br/>ex:<pre>anyscale_vpc_nat_max_ports_per_vm = 8192</pre> | `number` | `65536` | no |
| <a name="input_anyscale_vpc_nat_min_ports_per_vm"></a> [anyscale\_vpc\_nat\_min\_ports\_per\_vm](#input\_anyscale\_vpc\_nat\_min\_ports\_per\_vm) | (Optional) Minimum number of NAT ports allocated to each VM. Only applies when the module creates the NAT gateway (a new VPC with `anyscale_vpc_private_subnet_cidr` set).<br/><br/>- When dynamic port allocation is disabled, this is the fixed number of ports allocated to each VM. Decreasing this value breaks established connections.<br/>- When dynamic port allocation is enabled, the value must be a power of two between 32 and 32768.<br/>- Increasing this value may result in additional external NAT IP addresses being allocated.<br/><br/>ex:<pre>anyscale_vpc_nat_min_ports_per_vm = 1024</pre> | `number` | `32` | no |
| <a name="input_anyscale_vpc_private_subnet_cidr"></a> [anyscale\_vpc\_private\_subnet\_cidr](#input\_anyscale\_vpc\_private\_subnet\_cidr) | (Optional) The private subnet to create.<br/><br/>Anyscale recommends a /20 or larger CIDR block, but will accept a /24 or larger with a warning. The Anyscale VPC module will only create one private subnet in one region.<br/><br/>ex:<pre>anyscale_vpc_private_subnet_cidr = "10.100.0.0/20"</pre> | `string` | `null` | no |
| <a name="input_anyscale_vpc_private_subnet_name"></a> [anyscale\_vpc\_private\_subnet\_name](#input\_anyscale\_vpc\_private\_subnet\_name) | (Optional) The private subnet name.<br/><br/>This VPC terraform will only create one private subnet in one region.<br/>Overrides `anyscale_vpc_private_subnet_suffix` if provided.<br/><br/>ex:<pre>anyscale_vpc_private_subnet_name = "anyscale-private-subnet"</pre> | `string` | `null` | no |
| <a name="input_anyscale_vpc_private_subnet_suffix"></a> [anyscale\_vpc\_private\_subnet\_suffix](#input\_anyscale\_vpc\_private\_subnet\_suffix) | (Optional) The private subnet suffix.<br/><br/>Prepended with the VPC name and region to create a unique private subnet name.<br/>Overriden by `anyscale_vpc_private_subnet_name`.<br/><br/>ex:<pre>anyscale_vpc_private_subnet_suffix = "private"</pre> | `string` | `"private"` | no |
| <a name="input_anyscale_vpc_proxy_subnet_cidr"></a> [anyscale\_vpc\_proxy\_subnet\_cidr](#input\_anyscale\_vpc\_proxy\_subnet\_cidr) | (Optional) The proxy subnet to create.<br/><br/>Anyscale recommends a /22 or larger CIDR block. The Anyscale VPC module will only create one proxy subnet in one region.<br/>Anyscale uses Proxy Subnets for the load balancer as part of Anyscale Services.<br/><br/>ex:<pre>anyscale_vpc_proxy_subnet_cidr = "10.100.0.0/20"</pre> | `string` | `null` | no |
| <a name="input_anyscale_vpc_proxy_subnet_name"></a> [anyscale\_vpc\_proxy\_subnet\_name](#input\_anyscale\_vpc\_proxy\_subnet\_name) | (Optional) The proxy subnet name.<br/><br/>Overrides `anyscale_vpc_proxy_subnet_suffix` if provided.<br/><br/>This VPC terraform will only create one proxy subnet in one region. Proxy-Only subnets are used for Google Cloud Load Balancers.<br/>More information can be found in the [Google Cloud Load Balancer Documentation](https://cloud.google.com/load-balancing/docs/proxy-only-subnets).<br/><br/>ex:<pre>anyscale_vpc_proxy_subnet_name = "anyscale-proxy-subnet"</pre> | `string` | `null` | no |
| <a name="input_anyscale_vpc_proxy_subnet_suffix"></a> [anyscale\_vpc\_proxy\_subnet\_suffix](#input\_anyscale\_vpc\_proxy\_subnet\_suffix) | (Optional) The proxy subnet suffix.<br/><br/>Prepended with the VPC name and region to create a unique proxy subnet name.<br/>Overridden by `anyscale_vpc_proxy_subnet_name`.<br/><br/>ex:<pre>anyscale_vpc_proxy_subnet_suffix = "proxy"</pre> | `string` | `"proxy"` | no |
| <a name="input_anyscale_vpc_public_subnet_cidr"></a> [anyscale\_vpc\_public\_subnet\_cidr](#input\_anyscale\_vpc\_public\_subnet\_cidr) | (Optional) The public subnet to create.<br/><br/>This VPC terraform will only create one public subnet in one region.<br/><br/>ex:<pre>anyscale_vpc_public_subnet_cidr = "10.100.0.0/20"</pre> | `string` | `null` | no |
| <a name="input_anyscale_vpc_public_subnet_name"></a> [anyscale\_vpc\_public\_subnet\_name](#input\_anyscale\_vpc\_public\_subnet\_name) | (Optional) The public subnet name.<br/><br/>This VPC terraform will only create one public subnet in one region.<br/>Overrides `anyscale_vpc_public_subnet_suffix` if provided.<br/><br/>ex:<pre>anyscale_vpc_public_subnet_name = "anyscale-public-subnet"</pre> | `string` | `null` | no |
| <a name="input_anyscale_vpc_public_subnet_suffix"></a> [anyscale\_vpc\_public\_subnet\_suffix](#input\_anyscale\_vpc\_public\_subnet\_suffix) | (Optional) The public subnet suffix.<br/><br/>Prepended with the VPC name and region to create a unique public subnet name.<br/>Overridden by `anyscale_vpc_public_subnet_name`.<br/><br/>ex:<pre>anyscale_vpc_public_subnet_suffix = "public"</pre> | `string` | `"public"` | no |
| <a name="input_anyscale_workload_identity_account_id"></a> [anyscale\_workload\_identity\_account\_id](#input\_anyscale\_workload\_identity\_account\_id) | (Optional) The AWS Account ID for Anyscale. Only use this if you are instructed to do so.<br/><br/>This will override the sub-module variable: `anyscale_aws_account_id`<br/><br/>ex:<pre>anyscale_workload_identity_account_id = "123456789012"</pre> | `string` | `null` | no |
| <a name="input_anyscale_workload_identity_pool_description"></a> [anyscale\_workload\_identity\_pool\_description](#input\_anyscale\_workload\_identity\_pool\_description) | (Optional) The description of the workload identity pool.<br/><br/>ex:<pre>anyscale_workload_identity_pool_description = "Used to provide Anyscale access from AWS."</pre> | `string` | `"Used to provide Anyscale access from AWS."` | no |
| <a name="input_anyscale_workload_identity_pool_display_name"></a> [anyscale\_workload\_identity\_pool\_display\_name](#input\_anyscale\_workload\_identity\_pool\_display\_name) | (Optional) The display name of the workload identity pool.<br/><br/>Must be less than or equal to 32 chars.<br/><br/>ex:<pre>anyscale_workload_identity_pool_display_name = "Anyscale Cross Account Access"</pre> | `string` | `"Anyscale Cross Account Access"` | no |
| <a name="input_anyscale_workload_identity_pool_name"></a> [anyscale\_workload\_identity\_pool\_name](#input\_anyscale\_workload\_identity\_pool\_name) | (Optional) The name of the workload identity pool.<br/><br/>If it is not provided, the Anyscale Access role name is used.<br/><br/>ex:<pre>anyscale_workload_identity_pool_name = "anyscale-identitypool-access"</pre> | `string` | `null` | no |
| <a name="input_anyscale_workload_identity_pool_provider_name"></a> [anyscale\_workload\_identity\_pool\_provider\_name](#input\_anyscale\_workload\_identity\_pool\_provider\_name) | (Optional) The name of the workload identity pool provider.<br/><br/>If it is not provided, the Anyscale Access role name is used.<br/><br/>ex:<pre>anyscale_workload_identity_pool_provider_name = "anyscale-identitypool-access"</pre> | `string` | `null` | no |
| <a name="input_bucket_iam_member_additional_roles"></a> [bucket\_iam\_member\_additional\_roles](#input\_bucket\_iam\_member\_additional\_roles) | (Optional) List of roles to grant to the Anyscale Service Accounts on the storage bucket.<br/><br/>This allows you to append the defaults in the `google-anyscale-cloudstorage` module.<br/><br/>Default is an empty list but will be populated with the following roles via the module: ["roles/storage.objectAdmin", "roles/storage.legacyBucketWriter", "roles/storage.folderAdmin"]<br/><br/>ex:<pre>bucket_iam_member_additional_roles = ["roles/storage.objectAdmin"]</pre> | `list(string)` | `[]` | no |
| <a name="input_common_prefix"></a> [common\_prefix](#input\_common\_prefix) | (Optional) Common Prefix for all resources.<br/><br/>A common prefix to add to resources created (where prefixes are allowed).<br/>If paired with `use_common_name`, this will apply to all resources.<br/>If this is not paired with `use_common_name`, this applies to:<br/>  - CloudStorage Buckets<br/>  - IAM Resources<br/>  - Security Groups<br/>Resource specific prefixes override this variable.<br/>Max length is 30 characters.<br/><br/>ex:<pre>common_prefix = "anyscale-"</pre> | `string` | `null` | no |
| <a name="input_enable_anyscale_filestore"></a> [enable\_anyscale\_filestore](#input\_enable\_anyscale\_filestore) | (Optional) Determines if the Anyscale Filestore is created.<br/><br/>ex:<pre>enable_anyscale_filestore = true</pre> | `bool` | `true` | no |
| <a name="input_enable_anyscale_gcs"></a> [enable\_anyscale\_gcs](#input\_enable\_anyscale\_gcs) | (Optional) Determines if the Anyscale Cloud Storage bucket is created.<br/><br/>ex:<pre>enable_anyscale_gcs = true</pre> | `bool` | `true` | no |
| <a name="input_enable_anyscale_iam"></a> [enable\_anyscale\_iam](#input\_enable\_anyscale\_iam) | (Optional) Determines if the Anyscale IAM resources are created.<br/><br/>ex:<pre>enable_anyscale_iam = true</pre> | `bool` | `true` | no |
| <a name="input_enable_anyscale_loggingsink"></a> [enable\_anyscale\_loggingsink](#input\_enable\_anyscale\_loggingsink) | (Optional) Determines if the Anyscale Logging Sink sub-module is executed.<br/><br/>This sub-module will disable sending syslog events to the `_Default` Log Sink which can lead to extra logging costs.<br/><br/>ex:<pre>hcl<br/>enable_anyscale_loggingsink = true</pre> | `bool` | `true` | no |
| <a name="input_enable_anyscale_memorystore"></a> [enable\_anyscale\_memorystore](#input\_enable\_anyscale\_memorystore) | (Optional) Determines if the Anyscale Memorystore is created.<br/><br/>ex:<pre>enable_anyscale_memorystore = true</pre> | `bool` | `false` | no |
| <a name="input_enable_anyscale_vpc_firewall"></a> [enable\_anyscale\_vpc\_firewall](#input\_enable\_anyscale\_vpc\_firewall) | (Optional) Determines if the Anyscale VPC Firewall is created.<br/><br/>The Anyscale VPC Firewall is a Google Cloud VPC Firewall Policy that allows access to Anyscale resources.<br/><br/>ex:<pre>enable_anyscale_vpc_firewall = true</pre> | `bool` | `true` | no |
| <a name="input_enable_cloud_logging_monitoring"></a> [enable\_cloud\_logging\_monitoring](#input\_enable\_cloud\_logging\_monitoring) | (Optional) Determines if the Google Cloud Logging and Monitoring APIs are enabled.<br/><br/>If this is set to `true`, the following APIs will be enabled:<br/>  - logging.googleapis.com<br/>  - monitoring.googleapis.com<br/><br/>Additionally, the Anyscale Cluster Role will be granted access to the following roles:<br/>  - logging.logWriter<br/>  - monitoring.metricWriter<br/>  - monitoring.viewer<br/><br/>ex:<pre>enable_cloud_logging_monitoring = true</pre> | `bool` | `false` | no |
| <a name="input_enable_google_apis"></a> [enable\_google\_apis](#input\_enable\_google\_apis) | (Optional) Determines if the required Google APIs are enabled.<br/><br/>ex:<pre>enable_google_apis = true</pre> | `bool` | `true` | no |
| <a name="input_existing_cloudstorage_bucket_name"></a> [existing\_cloudstorage\_bucket\_name](#input\_existing\_cloudstorage\_bucket\_name) | (Optional) Existing Cloud Storage Bucket Name.<br/><br/>The name of an existing Cloud Storage bucket that you'd like to use. Please make sure that it meets the minimum requirements for Anyscale including:<br/>  - Bucket Policy<br/>  - CORS Policy<br/>  - Encryption configuration<br/><br/>If provided, this will skip creating a new Cloud Storage bucket with the Anyscale Cloud Storage module.<br/><br/>ex:<pre>existing_cloudstorage_bucket_name = "anyscale-bucket"</pre> | `string` | `null` | no |
| <a name="input_existing_filestore_instance_name"></a> [existing\_filestore\_instance\_name](#input\_existing\_filestore\_instance\_name) | (Optional) Existing Filestore Instance Name.<br/><br/>The name of an existing Filestore instance that you'd like to use.<br/>If provided, this will skip creating a new Filestore instance with the Anyscale Filestore module.<br/><br/>ex:<pre>existing_filestore_instance_name = "anyscale-filestore"</pre> | `string` | `null` | no |
| <a name="input_existing_memorystore_instance_name"></a> [existing\_memorystore\_instance\_name](#input\_existing\_memorystore\_instance\_name) | (Optional) The name of an existing Memorystore instance.<br/><br/>If this is provided, the Anyscale Memorystore module will skip creating a new Memorystore instance.<br/><br/>ex:<pre>existing_memorystore_instance_name = "anyscale-memorystore"</pre> | `string` | `null` | no |
| <a name="input_existing_project_id"></a> [existing\_project\_id](#input\_existing\_project\_id) | (Optional) An existing GCP Project ID.<br/><br/>If provided, this will skip creating resources with the Anyscale Project module.<br/><br/>ex:<pre>existing_project_id = "my-project-id"</pre> | `string` | `null` | no |
| <a name="input_existing_vpc_id"></a> [existing\_vpc\_id](#input\_existing\_vpc\_id) | (Optional) An existing VPC ID.<br/><br/>If provided, this module will skip creating a new VPC with the Anyscale VPC module.<br/>An existing VPC Subnet Name (`existing_vpc_subnet_name`) is also required if this is provided.<br/><br/>ex:<pre>existing_vpc_id = "projects/anyscale/global/networks/anyscale-network"</pre> | `string` | `null` | no |
| <a name="input_existing_vpc_name"></a> [existing\_vpc\_name](#input\_existing\_vpc\_name) | (Optional) An existing VPC Name.<br/><br/>If provided, this module will skip creating a new VPC with the Anyscale VPC module.<br/>An existing VPC Subnet Name (`existing_vpc_subnet_name`) is also required if this is provided.<br/><br/>ex:<pre>existing_vpc_name = "anyscale-vpc"</pre> | `string` | `null` | no |
| <a name="input_existing_vpc_subnet_name"></a> [existing\_vpc\_subnet\_name](#input\_existing\_vpc\_subnet\_name) | (Optional) Existing subnet name to create Anyscale resources in.<br/><br/>If provided, this will skip creating resources with the Anyscale VPC module.<br/>An existing VPC Name (`existing_vpc_name`) is also required if this is provided.<br/><br/>ex:<pre>existing_vpc_subnet_name = "anyscale-subnet"</pre> | `string` | `null` | no |
| <a name="input_existing_workload_identity_provider_name"></a> [existing\_workload\_identity\_provider\_name](#input\_existing\_workload\_identity\_provider\_name) | (Optional) The name of an existing workload identity provider to use.<br/><br/>If provided, will skip creating the workload identity pool and provider. The Workload Identity Provider can be in a different project.<br/><br/>You can retrieve the name of an existing Workload Identity Provider by running the following command:<pre>gcloud iam workload-identity-pools providers list --location global --workload-identity-pool anyscale-access-pool</pre>ex:<pre>existing_workload_identity_provider_name = "projects/1234567890/locations/global/workloadIdentityPools/anyscale-access-pool/providers/anyscale-access-provider"</pre> | `string` | `null` | no |
| <a name="input_ingress_from_machine_pool_cidr_ranges"></a> [ingress\_from\_machine\_pool\_cidr\_ranges](#input\_ingress\_from\_machine\_pool\_cidr\_ranges) | (Optional) CIDR Range for Anyscale Machine Pools.<br/><br/>If a CIDR range is provided, a firewall rule will be created to support [Anyscale Machine Pools](https://docs.anyscale.com/administration/cloud-deployment/machine-pools/).<br/><br/>ex:<pre>ingress_from_machine_pool_cidr_ranges = ["10.100.1.0/24","10.102.1.0/24"]</pre> | `list(string)` | `[]` | no |
| <a name="input_labels"></a> [labels](#input\_labels) | (Optional) A map of labels.<br/><br/>Labels to be added to all resources that accept labels.<br/>Resource dependent labels will be appended to this list.<br/><br/>ex:<pre>labels = {<br/>  application = "Anyscale",<br/>  environment = "prod"<br/>}</pre>Default is an empty map. | `map(string)` | `{}` | no |
| <a name="input_random_char_length"></a> [random\_char\_length](#input\_random\_char\_length) | (Optional) Random suffix character length<br/><br/>Determines the random suffix length that is used to generate a common name.<br/><br/>Certain Google resources have a hard limit on name lengths and this will allow<br/>the ability to control how many characters are added as a suffix.<br/>Many Google resources have a limit of 28 characters in length.<br/>Keep that in mind while setting this value.<br/>Must be >= 2 and <= 12.<br/><br/>ex:<pre>random_char_length = 4</pre> | `number` | `4` | no |
| <a name="input_security_group_enable_ssh_access"></a> [security\_group\_enable\_ssh\_access](#input\_security\_group\_enable\_ssh\_access) | (Optional) Determines if SSH access is allowed from configured CIDR ranges.<br/><br/>When set to false, the SSH (port 22) firewall rule is omitted from the<br/>ingress CIDR rules.<br/><br/>ex:<pre>security_group_enable_ssh_access = true</pre> | `bool` | `true` | no |
| <a name="input_shared_vpc_project_id"></a> [shared\_vpc\_project\_id](#input\_shared\_vpc\_project\_id) | (Optional) The ID of the project that hosts the shared VPC.<br/><br/>If provided, this will set the Project ID to the Shared VPC for the `google-anyscale-vpc-firewall` submodule.<br/>An existing VPC Name (`existing_vpc_name`) and VPC Subnet Name (`existing_vpc_subnet_name`) are also required if this is provided.<br/><br/>ex:<pre>shared_vpc_project_id = "anyscale-sharedvpc"</pre> | `string` | `null` | no |
| <a name="input_use_common_name"></a> [use\_common\_name](#input\_use\_common\_name) | (Optional) Determines if a standard name should be used across all resources.<br/><br/>- If set to true and `common_prefix` is also provided, the `common_prefix` will be used and prefixed to a common name.<br/>- If set to true and `common_prefix` is not provided, the prefix will be `anyscale-`<br/>- If set to true, this will also use a random suffix to avoid name collisions.<br/><br/>ex:<pre>use_common_name = true</pre> | `bool` | `false` | no |

## Outputs

| Name | Description |
| ---- | ----------- |
| <a name="output_cloudstorage_bucket_name"></a> [cloudstorage\_bucket\_name](#output\_cloudstorage\_bucket\_name) | The Google Cloud Storage bucket name. |
| <a name="output_cloudstorage_bucket_selflink"></a> [cloudstorage\_bucket\_selflink](#output\_cloudstorage\_bucket\_selflink) | The Google Cloud Storage self link. |
| <a name="output_cloudstorage_bucket_url"></a> [cloudstorage\_bucket\_url](#output\_cloudstorage\_bucket\_url) | The Google Cloud Storage url for the bucket. Will be in the format `gs://<bucket-name>`. |
| <a name="output_filestore_fileshare_name"></a> [filestore\_fileshare\_name](#output\_filestore\_fileshare\_name) | The Google Filestore fileshare name. |
| <a name="output_filestore_id"></a> [filestore\_id](#output\_filestore\_id) | The Google Filestore id. |
| <a name="output_filestore_ip_addresses"></a> [filestore\_ip\_addresses](#output\_filestore\_ip\_addresses) | The Google Filestore IP addresses. |
| <a name="output_filestore_location"></a> [filestore\_location](#output\_filestore\_location) | The Google Filestore location. |
| <a name="output_filestore_name"></a> [filestore\_name](#output\_filestore\_name) | The Google Filestore name. |
| <a name="output_iam_anyscale_access_service_acct_email"></a> [iam\_anyscale\_access\_service\_acct\_email](#output\_iam\_anyscale\_access\_service\_acct\_email) | The Google IAM Anyscale Access Service Account email. |
| <a name="output_iam_anyscale_access_service_acct_id"></a> [iam\_anyscale\_access\_service\_acct\_id](#output\_iam\_anyscale\_access\_service\_acct\_id) | The Google IAM Anyscale Access Service Account ID. |
| <a name="output_iam_anyscale_access_service_acct_name"></a> [iam\_anyscale\_access\_service\_acct\_name](#output\_iam\_anyscale\_access\_service\_acct\_name) | The Google IAM Anyscale Access Service Account name. |
| <a name="output_iam_anyscale_access_service_acct_unique_id"></a> [iam\_anyscale\_access\_service\_acct\_unique\_id](#output\_iam\_anyscale\_access\_service\_acct\_unique\_id) | The Google IAM Anyscale Access Service Account unique id. |
| <a name="output_iam_anyscale_cluster_node_service_acct_email"></a> [iam\_anyscale\_cluster\_node\_service\_acct\_email](#output\_iam\_anyscale\_cluster\_node\_service\_acct\_email) | The Google IAM Anyscale Cluster Node Service Account email. |
| <a name="output_iam_anyscale_cluster_node_service_acct_id"></a> [iam\_anyscale\_cluster\_node\_service\_acct\_id](#output\_iam\_anyscale\_cluster\_node\_service\_acct\_id) | The Google IAM Anyscale Cluster Node Service Account ID. |
| <a name="output_iam_anyscale_cluster_node_service_acct_name"></a> [iam\_anyscale\_cluster\_node\_service\_acct\_name](#output\_iam\_anyscale\_cluster\_node\_service\_acct\_name) | The Google IAM Anyscale Cluster Node Service Accpimt name. |
| <a name="output_iam_anyscale_cluster_node_service_acct_unique_id"></a> [iam\_anyscale\_cluster\_node\_service\_acct\_unique\_id](#output\_iam\_anyscale\_cluster\_node\_service\_acct\_unique\_id) | The Google IAM Anyscale Cluster Node Service Account unique id. |
| <a name="output_iam_workload_identity_pool_id"></a> [iam\_workload\_identity\_pool\_id](#output\_iam\_workload\_identity\_pool\_id) | The Google IAM Anyscale Workload Identity Pool id. |
| <a name="output_iam_workload_identity_pool_name"></a> [iam\_workload\_identity\_pool\_name](#output\_iam\_workload\_identity\_pool\_name) | The Google IAM Anyscale Workload Identity Pool name. |
| <a name="output_iam_workload_identity_provider_id"></a> [iam\_workload\_identity\_provider\_id](#output\_iam\_workload\_identity\_provider\_id) | The Google IAM Anyscale Workload Identity Provider id. |
| <a name="output_iam_workload_identity_provider_name"></a> [iam\_workload\_identity\_provider\_name](#output\_iam\_workload\_identity\_provider\_name) | The Google IAM Anyscale Workload Identity Provider name. |
| <a name="output_memorystore_current_location_id"></a> [memorystore\_current\_location\_id](#output\_memorystore\_current\_location\_id) | The current zone where the Redis endpoint is placed. |
| <a name="output_memorystore_host"></a> [memorystore\_host](#output\_memorystore\_host) | The IP address of the instance. |
| <a name="output_memorystore_id"></a> [memorystore\_id](#output\_memorystore\_id) | The memorystore instance ID. |
| <a name="output_memorystore_port"></a> [memorystore\_port](#output\_memorystore\_port) | The port number of the exposed Redis endpoint. |
| <a name="output_memorystore_region"></a> [memorystore\_region](#output\_memorystore\_region) | The region the instance lives in. |
| <a name="output_private_subnet_cidr"></a> [private\_subnet\_cidr](#output\_private\_subnet\_cidr) | The Google VPC private subnet cidr. |
| <a name="output_private_subnet_id"></a> [private\_subnet\_id](#output\_private\_subnet\_id) | The Google VPC private subnet id. |
| <a name="output_private_subnet_name"></a> [private\_subnet\_name](#output\_private\_subnet\_name) | The Google VPC private subnet name. |
| <a name="output_private_subnet_region"></a> [private\_subnet\_region](#output\_private\_subnet\_region) | The Google VPC private subnet region. |
| <a name="output_project_id"></a> [project\_id](#output\_project\_id) | The Google Project id. |
| <a name="output_project_name"></a> [project\_name](#output\_project\_name) | The Google Project name. |
| <a name="output_public_subnet_cidr"></a> [public\_subnet\_cidr](#output\_public\_subnet\_cidr) | The Google VPC public subnet cidr. |
| <a name="output_public_subnet_id"></a> [public\_subnet\_id](#output\_public\_subnet\_id) | The Google VPC public subnet id. |
| <a name="output_public_subnet_name"></a> [public\_subnet\_name](#output\_public\_subnet\_name) | The Google VPC public subnet name. |
| <a name="output_public_subnet_region"></a> [public\_subnet\_region](#output\_public\_subnet\_region) | The Google VPC public subnet region. |
| <a name="output_vpc_firewall_id"></a> [vpc\_firewall\_id](#output\_vpc\_firewall\_id) | The Google VPC firewall policy id. |
| <a name="output_vpc_firewall_policy_name"></a> [vpc\_firewall\_policy\_name](#output\_vpc\_firewall\_policy\_name) | The Google VPC firewall policy name. |
| <a name="output_vpc_firewall_selflink"></a> [vpc\_firewall\_selflink](#output\_vpc\_firewall\_selflink) | The Google VPC firewall policy self link. |
| <a name="output_vpc_id"></a> [vpc\_id](#output\_vpc\_id) | The Google VPC id. |
| <a name="output_vpc_name"></a> [vpc\_name](#output\_vpc\_name) | The Google VPC network name. |
| <a name="output_vpc_selflink"></a> [vpc\_selflink](#output\_vpc\_selflink) | The Google VPC self link. |
<!-- END_TF_DOCS -->

<!-- References -->
[Terraform]: https://www.terraform.io
[Issues]: https://github.com/anyscale/terraform-google-anyscale-cloudfoundation-modules/issues
