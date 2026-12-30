# anyscale-v2-vpc-shared example

This example builds the Google Cloud resources that an Anyscale Cloud runs on, in a project that you already have and on
a Shared VPC from another project (the host project), and registers the cloud with the Anyscale provider in the same
apply. The resources share a common name: a standard prefix and a random suffix.

It builds:

- The Google Cloud APIs that Anyscale needs, turned on in your project
- A firewall policy in the host project (optional)
- A Cloud Storage bucket and a Filestore instance
- Service accounts, IAM roles and a workload identity provider
- The Anyscale Cloud that uses them

## Before you start

- Install Terraform or OpenTofu, 1.9.0 or later. With OpenTofu, run `tofu` instead of `terraform`.
- Sign in to Google Cloud, for example with `gcloud auth login --update-adc`, which signs in both `gcloud` and
  Terraform. You need permission to create these resources in your project, and in the host project if this example
  creates the firewall policy.
- In the host project, share a VPC and a subnet with your project, and set up [Private Service
  Access](https://cloud.google.com/filestore/docs/shared-vpc#enable-psa) on the VPC for Filestore. Enable the Service
  Networking API in both projects.
- Get an Anyscale token with permission to create clouds: install the Anyscale CLI and run `anyscale login`, or export
  `ANYSCALE_CLI_TOKEN`. The token decides which Anyscale organization the cloud belongs to and which one may sign in to
  the project.

## Create the cloud

1. In `examples/anyscale-v2-vpc-shared`, create a `terraform.tfvars` file:

   ```hcl
   anyscale_cloud_name          = "my-anyscale-cloud"
   anyscale_google_region       = "us-central1"
   anyscale_google_zone         = "us-central1-a"
   existing_project_id          = "my-project"
   shared_vpc_project_id        = "my-host-project"
   existing_vpc_name            = "my-shared-vpc"
   existing_vpc_subnet_name     = "my-shared-subnet"
   customer_ingress_cidr_ranges = "203.0.113.10/32"
   ```

   The plan doesn't show whether a cloud already exists, so choose a name that no other cloud in your organization uses.
   You can't change it later. The subnet must be in `anyscale_google_region`. Set `customer_ingress_cidr_ranges` to the
   addresses that need to reach your clusters. If the VPC already has a firewall policy, also set
   `enable_anyscale_vpc_firewall = false` and `existing_firewall_policy_name` to its name, and check [its
   rules](#rules-for-your-own-firewall-policy).

2. Create the resources and the cloud:

   ```sh
   terraform init
   terraform plan
   terraform apply
   ```

3. In the host project, grant the Compute Network User role (`roles/compute.networkUser`) to the Anyscale access service
   account before you run workloads. `terraform state show anyscale_cloud.this` shows the account as
   `controlplane_service_account_email`.

### Rules for your own firewall policy

Terraform doesn't change or check a firewall policy that you already have. It must allow:

- All egress, and all ingress from the subnet's own range
- TCP 443 from the addresses that need to reach your clusters, and TCP 22 for SSH
- For Anyscale services, TCP 8000 from Google Cloud's health checks, `35.191.0.0/16` and `130.211.0.0/22`

## Finish the setup

Add the ID that `terraform output -raw anyscale_cloud_id` prints to `terraform.tfvars`, and keep it set:

```hcl
anyscale_cloud_id = "cld_1234567890abcdef"
```

Then run `terraform apply` again. It adds the ID to the labels of the bucket and Filestore instance, and to the
descriptions of the two service accounts.

## If you already registered this cloud with the CLI

Terraform can import the cloud instead of creating one. Import only a cloud that has these Google Cloud resources as its
primary resource, not one that added them later with `anyscale cloud resource create`. **If the live cloud's fixed
settings differ from this configuration, applying deletes the live cloud and creates a new one, so apply only when the
plan says `1 to import` and `0 to destroy`.** The fixed settings are the cloud provider (Google Cloud), the compute
stack (virtual machines), the region, the project, the workload identity provider, the VPC, the Shared VPC host project,
the Memorystore instance (none here), the access service account, and whether the cloud is private (this one is public).

1. Start from the Terraform state that manages these resources: use the same backend, or copy `terraform.tfstate` and
   `terraform.tfvars` into this folder. In `terraform.tfvars`, remove `anyscale_org_id`, and set `anyscale_cloud_name`
   and `anyscale_cloud_id` to the name and ID that `anyscale cloud list` shows. For your own firewall policy, use
   the settings from [Create the cloud](#create-the-cloud), with the policy that the cloud was registered with.
2. Applying turns off automatic user access, lineage tracking and aggregated logs. To keep one, add
   `auto_add_user = true`, `lineage_tracking_enabled = true` or `aggregated_logs_enabled = true` to the `anyscale_cloud`
   resource in `cloud.tf`. Organizations that use role bindings can refuse `auto_add_user = true`.
3. Run `terraform init -upgrade` and `terraform plan`. New labels and descriptions are expected. If the plan changes
   another setting of the cloud that you want to keep, set it in `cloud.tf` and plan again.
4. When the plan says `1 to import` and `0 to destroy`, run `terraform apply`. Keep `anyscale_cloud_id` set.

To keep using the CLI, stay on your current module release or follow the [`anyscale-v2`](../anyscale-v2/) example.

## Delete the cloud

`terraform destroy` deletes the cloud, then the Google Cloud resources that this example created. This can't be undone,
and it also applies to a cloud that you imported. The projects, VPC and subnet stay, and so does your own firewall
policy.

1. Delete the cloud's services, stop its workloads, and back up anything you need from the bucket. Note the
   `controlplane_service_account_email` that `terraform state show anyscale_cloud.this` shows.
2. Empty the bucket, then destroy. The bucket is never empty once a job has run, because Anyscale stores logs and
   cached image layers there. `terraform state show anyscale_cloud.this` shows it as `bucket_name = "gs://<bucket>"`.

   ```sh
   gcloud storage rm "gs://<bucket>/**"
   terraform destroy
   ```

   If new files stop the destroy, run both commands again. If the cloud has run a service, removing its load balancer can
   take longer than the 30 minutes that the provider waits. In that case, run `terraform destroy` again.
3. In the host project, remove the Compute Network User role that you granted to that account.
4. Remove `anyscale_cloud_id` from `terraform.tfvars` before you use this configuration again.

## Troubleshooting

- **`anyscale cloud verify` reports the cloud as `FAILED`.** This can happen when the Infrastructure Manager API
  (`config.googleapis.com`) is off. Our test job ran without it. If you answer `y` when the command offers to enable the
  API, that changes your project outside Terraform. The command also asks whether the access service account's
  permissions are enough. Answer `y`: the module gives it a custom role instead of Editor or Owner.
- **The plan can't find the cloud's ID or name.** Check `anyscale_cloud_id`, `anyscale_cloud_name` and the token. Remove
  `anyscale_cloud_id` only if the cloud is really gone.
- **The identity pool was deleted before the cloud**, so Anyscale can't sign in to delete the cloud. For 30 days, Google
  Cloud can restore the pool and its provider with
  [`undelete`](https://cloud.google.com/iam/docs/manage-workload-identity-pools-providers#undelete-pool). If Terraform
  deleted them, import them into the state again. Before you delete the cloud, run `terraform apply` only if the plan
  keeps the cloud.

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
| <a name="module_google_anyscale_v2_vpc_shared"></a> [google\_anyscale\_v2\_vpc\_shared](#module\_google\_anyscale\_v2\_vpc\_shared) | ../.. | n/a |

## Resources

| Name | Type |
| ---- | ---- |
| [anyscale_cloud.this](https://registry.terraform.io/providers/anyscale/anyscale/latest/docs/resources/cloud) | resource |
| [anyscale_clouds.existing](https://registry.terraform.io/providers/anyscale/anyscale/latest/docs/data-sources/clouds) | data source |
| [anyscale_organization.current](https://registry.terraform.io/providers/anyscale/anyscale/latest/docs/data-sources/organization) | data source |

## Inputs

| Name | Description | Type | Default | Required |
| ---- | ----------- | ---- | ------- | :------: |
| <a name="input_anyscale_cloud_name"></a> [anyscale\_cloud\_name](#input\_anyscale\_cloud\_name) | (Required) The name of the Anyscale Cloud to register. It can't be changed later.<br/><br/>Choose a name that no other cloud in your organization uses. If you already registered these resources with the<br/>Anyscale CLI, use that cloud's name and also set `anyscale_cloud_id`.<br/><br/>ex:<pre>anyscale_cloud_name = "my-anyscale-cloud"</pre> | `string` | n/a | yes |
| <a name="input_anyscale_google_region"></a> [anyscale\_google\_region](#input\_anyscale\_google\_region) | (Required) Google region to deploy Anyscale resources. | `string` | n/a | yes |
| <a name="input_anyscale_google_zone"></a> [anyscale\_google\_zone](#input\_anyscale\_google\_zone) | (Required) Google zone to deploy Anyscale resources. | `string` | n/a | yes |
| <a name="input_customer_ingress_cidr_ranges"></a> [customer\_ingress\_cidr\_ranges](#input\_customer\_ingress\_cidr\_ranges) | The IPv4 CIDR blocks that allows access Anyscale clusters.<br/>These are added to the firewall and allows port 443 (https) and 22 (ssh) access.<br/>ex: `52.1.1.23/32,10.1.0.0/16'<br/>` | `string` | n/a | yes |
| <a name="input_existing_project_id"></a> [existing\_project\_id](#input\_existing\_project\_id) | (Required) Google project ID to deploy Anyscale resources.<br/><br/>ex:<pre>existing_project_id = "anyscale-project"</pre> | `string` | n/a | yes |
| <a name="input_anyscale_cloud_id"></a> [anyscale\_cloud\_id](#input\_anyscale\_cloud\_id) | (Optional) The ID of the Anyscale Cloud, once it exists.<br/><br/>Set this in two cases:<br/>  - After the first apply, to the `anyscale_cloud_id` output. Applying again labels the resources with the cloud ID.<br/>  - Before the first apply, if the cloud is already registered. Terraform then imports the cloud instead of creating one.<br/><br/>Keep it set afterwards. Every plan then checks that the token can see a cloud with this ID and name.<br/><br/>ex:<pre>anyscale_cloud_id = "cld_1234567890abcdef"</pre> | `string` | `null` | no |
| <a name="input_anyscale_deploy_env"></a> [anyscale\_deploy\_env](#input\_anyscale\_deploy\_env) | (Optional) Anyscale deploy environment. Used in resource names and tags. | `string` | `"production"` | no |
| <a name="input_enable_anyscale_vpc_firewall"></a> [enable\_anyscale\_vpc\_firewall](#input\_enable\_anyscale\_vpc\_firewall) | (Optional) Determines if the Anyscale VPC Firewall is created.<br/><br/>ex:<pre>enable_anyscale_vpc_firewall = true</pre> | `bool` | `true` | no |
| <a name="input_existing_firewall_policy_name"></a> [existing\_firewall\_policy\_name](#input\_existing\_firewall\_policy\_name) | (Optional) The name of an existing firewall policy in the Shared VPC project.<br/><br/>Used only to register the Anyscale Cloud, and only when `enable_anyscale_vpc_firewall` is `false`. The policy must be associated with the VPC.<br/>Set it if you turn the firewall off. With `null`, Terraform sends no firewall policy to Anyscale, which might reject a new cloud without one. The VPC still needs the firewall rules listed in the README.<br/><br/>ex:<pre>existing_firewall_policy_name = "anyscale-firewall-policy"</pre> | `string` | `null` | no |
| <a name="input_existing_vpc_name"></a> [existing\_vpc\_name](#input\_existing\_vpc\_name) | (Required) An existing VPC Name.<br/><br/>If provided, this module will skip creating a new VPC with the Anyscale VPC module.<br/>An existing VPC Subnet Name (`existing_vpc_subnet_name`) is also required if this is provided.<br/><br/>ex:<pre>existing_vpc_name = "anyscale-vpc"</pre> | `string` | `null` | no |
| <a name="input_existing_vpc_subnet_name"></a> [existing\_vpc\_subnet\_name](#input\_existing\_vpc\_subnet\_name) | (Required) Existing subnet name to create Anyscale resources in.<br/><br/>If provided, this will skip creating resources with the Anyscale VPC module.<br/>An existing VPC Name (`existing_vpc_name`) is also required if this is provided.<br/><br/>ex:<pre>existing_vpc_subnet_name = "anyscale-subnet"</pre> | `string` | `null` | no |
| <a name="input_labels"></a> [labels](#input\_labels) | (Optional) A map of labels to all resources that accept labels. | `map(string)` | <pre>{<br/>  "environment": "test",<br/>  "test": true<br/>}</pre> | no |
| <a name="input_shared_vpc_project_id"></a> [shared\_vpc\_project\_id](#input\_shared\_vpc\_project\_id) | (Required) Google project ID for the Shared VPC.<br/><br/>If provided, the firewall resources will be created in the Shared VPC Project.<br/><br/>An existing VPC Name (`existing_vpc_name`) and existing Subnet Name (`existing_vpc_subnet_name`) are also required when this is provided.<br/><br/>ex:<pre>shared_vpc_project_id = "anyscale-vpc"</pre> | `string` | `null` | no |

## Outputs

| Name | Description |
| ---- | ----------- |
| <a name="output_anyscale_cloud_id"></a> [anyscale\_cloud\_id](#output\_anyscale\_cloud\_id) | The ID of the registered Anyscale Cloud. After the first apply, set the anyscale\_cloud\_id variable to this value and apply again. |
| <a name="output_anyscale_cloud_name"></a> [anyscale\_cloud\_name](#output\_anyscale\_cloud\_name) | The name of the registered Anyscale Cloud. |
<!-- END_TF_DOCS -->
