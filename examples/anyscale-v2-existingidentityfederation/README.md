# anyscale-v2-existingidentityfederation example

This example builds the Google Cloud resources that an Anyscale Cloud runs on, in a project that you already have, and
registers the cloud with the Anyscale provider in the same apply. Anyscale signs in through a workload identity provider
that you already have, which Terraform doesn't change. The resources share a common name: a standard prefix and a random
suffix.

It builds:

- The Google Cloud APIs that Anyscale needs, turned on in your project
- A VPC with a public subnet, and a firewall policy
- A Cloud Storage bucket and a Filestore instance
- Service accounts and IAM roles, for your existing workload identity pool
- The Anyscale Cloud that uses them

## Before you start

- Install Terraform or OpenTofu, 1.9.0 or later. With OpenTofu, run `tofu` instead of `terraform`.
- Sign in to Google Cloud, for example with `gcloud auth login --update-adc`, which signs in both `gcloud` and
  Terraform. You need an existing project and permission to create these resources in it.
- Have a workload identity provider that [accepts your Anyscale organization](#check-the-workload-identity-provider). It
  can be in another project.
- Get an Anyscale token with permission to create clouds: install the Anyscale CLI and run `anyscale login`, or export
  `ANYSCALE_CLI_TOKEN`. The token decides which Anyscale organization the cloud belongs to. Your identity provider
  decides which one may sign in to the project.

### Check the workload identity provider

```sh
gcloud iam workload-identity-pools providers describe <provider ID> \
  --workload-identity-pool=<pool ID> --location=global --project=<project ID> \
  --format='value(name, aws.accountId, attributeCondition)'
```

- The name, which holds the project number, is the value for `existing_workload_identity_provider_name`.
- The AWS account must be Anyscale's, `525325868955`.
- The condition must accept your organization, for example
  `google.subject.startsWith("arn:aws:sts::525325868955:assumed-role/gcp_if_<Anyscale organization ID>")`.

Every identity that the pool accepts can use the Anyscale access service account, so check the conditions of its other
providers too.

## Create the cloud

1. In `examples/anyscale-v2-existingidentityfederation`, create a `terraform.tfvars` file:

   ```hcl
   anyscale_cloud_name                      = "my-anyscale-cloud"
   anyscale_google_region                   = "us-central1"
   anyscale_google_zone                     = "us-central1-a"
   existing_project_id                      = "my-project"
   existing_workload_identity_provider_name = "projects/123456789012/locations/global/workloadIdentityPools/my-pool/providers/my-provider"
   customer_ingress_cidr_ranges             = "203.0.113.10/32"
   ```

   The plan doesn't show whether a cloud already exists, so choose a name that no other cloud in your organization uses.
   You can't change it later. Set `customer_ingress_cidr_ranges` to the addresses that need to reach your clusters.

2. Create the resources and the cloud:

   ```sh
   terraform init
   terraform plan
   terraform apply
   ```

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
stack (virtual machines), the region, the project, the workload identity provider, the VPC, the Shared VPC host project
(none here), the Memorystore instance (none here), the access service account, and whether the cloud is private (this
one is public).

1. Start from the Terraform state that manages these resources: use the same backend, or copy `terraform.tfstate` and
   `terraform.tfvars` into this folder. In `terraform.tfvars`, remove `anyscale_org_id`, and set `anyscale_cloud_name`
   and `anyscale_cloud_id` to the name and ID that `anyscale cloud list` shows.
2. Applying turns off automatic user access, lineage tracking and aggregated logs. To keep one, add
   `auto_add_user = true`, `lineage_tracking_enabled = true` or `aggregated_logs_enabled = true` to the `anyscale_cloud`
   resource in `cloud.tf`. Organizations that use role bindings can refuse `auto_add_user = true`.
3. Run `terraform init -upgrade` and `terraform plan`. New labels and descriptions are expected. If the plan changes
   another setting of the cloud that you want to keep, set it in `cloud.tf` and plan again.
4. When the plan says `1 to import` and `0 to destroy`, run `terraform apply`. Keep `anyscale_cloud_id` set.

To keep using the CLI, stay on your current module release or follow the [`anyscale-v2`](../anyscale-v2/) example.

## Delete the cloud

`terraform destroy` deletes the cloud, then the Google Cloud resources that this example created. This can't be undone,
and it also applies to a cloud that you imported. The project and the workload identity provider stay. Keep the provider
until the cloud is deleted, because Anyscale signs in through it.

1. Delete the cloud's services, stop its workloads, and back up anything you need from the bucket.
2. Empty the bucket, then destroy. The bucket is never empty once a job has run, because Anyscale stores logs and
   cached image layers there. `terraform state show anyscale_cloud.this` shows it as `bucket_name = "gs://<bucket>"`.

   ```sh
   gcloud storage rm "gs://<bucket>/**"
   terraform destroy
   ```

   If new files stop the destroy, run both commands again. If the cloud has run a service, removing its load balancer can
   take longer than the 30 minutes that the provider waits. In that case, run `terraform destroy` again.
3. Remove `anyscale_cloud_id` from `terraform.tfvars` before you use this configuration again.

## Troubleshooting

- **`anyscale cloud verify` reports the cloud as `FAILED`.** This can happen when the Infrastructure Manager API
  (`config.googleapis.com`) is off. Our test job ran without it. If you answer `y` when the command offers to enable the
  API, that changes your project outside Terraform. The command also asks whether the access service account's
  permissions are enough. Answer `y`: the module gives it a custom role instead of Editor or Owner.
- **The plan can't find the cloud's ID or name.** Check `anyscale_cloud_id`, `anyscale_cloud_name` and the token. Remove
  `anyscale_cloud_id` only if the cloud is really gone.
- **The identity provider or its pool was deleted before the cloud**, so Anyscale can't sign in to delete the cloud. For
  30 days, Google Cloud can restore them with
  [`undelete`](https://cloud.google.com/iam/docs/manage-workload-identity-pools-providers#undelete-pool). Before you
  delete the cloud, run `terraform apply` only if the plan keeps the cloud.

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
| <a name="input_anyscale_cloud_name"></a> [anyscale\_cloud\_name](#input\_anyscale\_cloud\_name) | (Required) The name of the Anyscale Cloud to register. It can't be changed later.<br/><br/>Choose a name that no other cloud in your organization uses. If you already registered these resources with the<br/>Anyscale CLI, use that cloud's name and also set `anyscale_cloud_id`.<br/><br/>ex:<pre>anyscale_cloud_name = "my-anyscale-cloud"</pre> | `string` | n/a | yes |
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
