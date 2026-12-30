# anyscale-v2-commonname example

This example builds the Google Cloud resources that an Anyscale Cloud runs on, all sharing a common name (a standard
prefix and a random suffix), and registers the cloud with the Anyscale provider in the same apply.

## Warning: importing can replace a live cloud

If you already registered these resources with the Anyscale CLI, setting `anyscale_cloud_id` makes Terraform import that
cloud. This works only for an Anyscale Cloud on Google Cloud that runs on virtual machines, not on Kubernetes. **If the
live cloud differs from this configuration in any of these, applying deletes the live cloud and creates a new one:**

- the cloud provider (Google Cloud) or the compute stack (virtual machines)
- the region
- the Google Cloud project
- the workload identity provider
- the VPC
- the Shared VPC host project (this example sets none, so a live cloud that has one is replaced)
- the Memorystore instance (this example sets none, so a live cloud that has one is replaced)
- the private network flag (this example registers a public cloud)
- the service account that Anyscale signs in as (the access service account)

**Apply an import only when the plan says `1 to import` and `0 to destroy`.** If the plan says `forces replacement` or
`must be replaced`, stop, and make the configuration match the live cloud. A deleted cloud can't be restored. Follow
[If you already registered this cloud with the CLI](#if-you-already-registered-this-cloud-with-the-cli).

## What it builds

- Project
- Enabling Cloud APIs on the Project
- Cloud Storage Bucket - Standard
- IAM Roles
- VPC with publicly routed subnets (no internal)
- VPC Firewall
- FileStore
- An Anyscale Cloud that uses the resources above

## Before you start

You need:

- Terraform 1.9.0 or later, or OpenTofu 1.9.0 or later. The commands below use `terraform`; `tofu` works the same.
- Google Cloud credentials that the Google provider can read, for example from `gcloud auth application-default login`.
  Since this creates a new project, the user or role that runs this example needs the `roles/billing.user` permission to
  tie the project to a Billing Account.
- An Anyscale token. Install the Anyscale CLI and run `anyscale login`, which writes the token file the provider
  reads, or export `ANYSCALE_CLI_TOKEN`. Don't put the token in a `.tf` or `.tfvars` file.

**The token chooses the Anyscale organization that can use these resources.** The example reads the organization ID from
the token and lets only that organization sign in to the Google Cloud project. If you later plan with a token for another
organization, the plan changes the workload identity provider's `attribute_condition`. Applying it would lock out the
organization that owns the cloud. Once `anyscale_cloud_id` is set, a normal plan or apply stops with an error instead.
**Destroy has no such protection**: with the wrong token it can delete the Google Cloud resources and leave the cloud
behind. See [Delete the cloud](#delete-the-cloud).

## Create the cloud

These steps create a new cloud and new Google Cloud resources.

1. In a checkout of this repository, change to `examples/anyscale-v2-commonname`, and create a `terraform.tfvars`
   file:

   ```hcl
   anyscale_cloud_name          = "my-anyscale-cloud"
   anyscale_google_region       = "us-central1"
   anyscale_google_zone         = "us-central1-a"
   root_folder_number           = "123456789012"
   billing_account_id           = "000000-000000-000000"
   customer_ingress_cidr_ranges = "203.0.113.10/32"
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

These are in-place changes. They add the ID to the `anyscale-cloud-id` label on the project, bucket and Filestore, and
to the descriptions of the two service accounts. The plan should show no change to the cloud and nothing to destroy.

Until you set the ID, every plan warns that a cloud with this name already exists. That is your own cloud, so the
warning is expected, and setting the ID stops it. With the ID set, every normal plan and apply also checks that your token
can see a cloud with this ID and name, and stops if it can't. `terraform destroy` and `terraform plan -destroy` don't make
this check.

## If you already registered this cloud with the CLI

Read [the warning above](#warning-importing-can-replace-a-live-cloud) first. Start from the Terraform state that manages
these Google Cloud resources. If the plan would create the project, VPC or bucket, or add a cloud, stop and check the
workspace, state and inputs.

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

`terraform destroy` deletes the Anyscale Cloud as well as the Google Cloud resources, including the project. This can't
be undone, and it also deletes a cloud that you imported.

**Before you destroy, make sure the plan deletes the cloud.** If your token belongs to another organization or has lost
access, the provider treats the cloud as already deleted. The destroy plan then lists only the Google Cloud resources,
with no warning, even when `anyscale_cloud_id` is set. Applying it deletes the project and Anyscale's way to sign in,
while the cloud still exists.

1. Check that your Anyscale token belongs to the organization that owns the cloud: `anyscale cloud list`, run with the
   same token, must show the cloud's name and ID. Then run:

   ```sh
   terraform plan -destroy
   ```

   Go on only if the plan has the full line `anyscale_cloud.this will be destroyed`, with the `id` you expect below it.
   The address alone proves nothing: Terraform also prints `anyscale_cloud.this: Refreshing state...` for a cloud that
   it then leaves out of the plan. **If the full line is missing, stop**, unless you have confirmed in the Anyscale
   console, signed in to the organization that owns the cloud, that it is already gone. This holds after an earlier
   destroy too, because the provider can count a cloud as deleted while it still exists.
2. Delete the cloud's services and stop its workloads. Deleting a service can leave its load balancer behind; deleting
   the cloud removes it.
3. Back up anything you need, and empty the bucket. A bucket that isn't empty stops the destroy after the cloud is
   already gone.
4. Run `terraform destroy` with the same token, and without `-auto-approve`. Before you answer `yes`, look again for the
   full line `anyscale_cloud.this will be destroyed` with the `id` you expect. If it is missing, answer `no`,
   unless you have confirmed, as in step 1, that the cloud is already gone.

   Terraform deletes the cloud first, then the Google Cloud resources, because Anyscale signs in through the identity
   pool and uses the access service account to remove the load balancers. Deleting the cloud can take several minutes,
   and times out after 30. If it fails, fix what the error names and repeat this step.
5. Confirm in the Anyscale console, signed in to the organization that owns the cloud, that the cloud is gone. **A
   destroy that finishes isn't proof**: if deleting the cloud times out and the token has lost access, the provider
   counts the cloud as deleted, with no warning. If the cloud is still there, Anyscale may need its way to sign in back
   before it can delete it. See
   [If the identity pool was deleted before the cloud](#if-the-identity-pool-was-deleted-before-the-cloud).
6. Once the cloud is gone, remove `anyscale_cloud_id` from `terraform.tfvars` before you use this configuration again.

### If a plan can't find the cloud

With `anyscale_cloud_id` set, a normal plan or apply fails when the token can't see a cloud with that ID and name:

- `Resource precondition failed`, if the cloud is still in the Terraform state, or if the ID exists but the name is
  different. The provider may also warn `Cloud Treated As Deleted`.
- `Cannot import non-existent remote object`, if the cloud isn't in the state and the token can't see the ID.

The ID or name may be mistyped, the token may be wrong, or the cloud may have been deleted. **Check the ID, the name and
the token first.** Remove `anyscale_cloud_id` only after you have confirmed that the cloud is gone. Without the ID, the
next apply creates a new cloud, or takes over a cloud that the token can see and that has the same name. With another
organization's token, it also locks out the organization that owns the cloud.

### If the identity pool was deleted before the cloud

Anyscale then can't sign in, so the cloud can't be deleted cleanly. Google Cloud keeps a deleted pool and its provider for
30 days, and you can't reuse their IDs until then. If the project was deleted too, restore it first with
`gcloud projects undelete <project ID>`, which also works for 30 days. Then restore both:

```sh
gcloud iam workload-identity-pools undelete <pool ID> --location=global --project=<project ID>
gcloud iam workload-identity-pools providers undelete <provider ID> \
  --workload-identity-pool=<pool ID> --location=global --project=<project ID>
```

The first command can restore the provider too; the second then has nothing to do. If Terraform deleted them, import them
back into the state:

```sh
terraform import \
  'module.google_anyscale_v2_commonname.module.google_anyscale_iam.google_iam_workload_identity_pool.anyscale_pool[0]' \
  projects/<project ID>/locations/global/workloadIdentityPools/<pool ID>
terraform import \
  'module.google_anyscale_v2_commonname.module.google_anyscale_iam.google_iam_workload_identity_pool_provider.anyscale_pool[0]' \
  projects/<project ID>/locations/global/workloadIdentityPools/<pool ID>/providers/<provider ID>
```

Then run `terraform apply` to put back anything else that is missing, check that its plan doesn't replace the cloud, and
follow the steps in [Delete the cloud](#delete-the-cloud) again.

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
| <a name="module_google_anyscale_v2_commonname"></a> [google\_anyscale\_v2\_commonname](#module\_google\_anyscale\_v2\_commonname) | ../.. | n/a |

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
| <a name="input_billing_account_id"></a> [billing\_account\_id](#input\_billing\_account\_id) | (Required) Google billing account ID to deploy Anyscale resources. | `string` | n/a | yes |
| <a name="input_customer_ingress_cidr_ranges"></a> [customer\_ingress\_cidr\_ranges](#input\_customer\_ingress\_cidr\_ranges) | The IPv4 CIDR blocks that allows access Anyscale clusters.<br/>These are added to the firewall and allows port 443 (https) and 22 (ssh) access.<br/>ex: `52.1.1.23/32,10.1.0.0/16'<br/>` | `string` | n/a | yes |
| <a name="input_root_folder_number"></a> [root\_folder\_number](#input\_root\_folder\_number) | (Required) Google Folder number to deploy Anyscale resources. Will create a new sub-project by default. | `string` | n/a | yes |
| <a name="input_anyscale_cloud_id"></a> [anyscale\_cloud\_id](#input\_anyscale\_cloud\_id) | (Optional) The ID of the Anyscale Cloud, once it exists.<br/><br/>Set this in two cases:<br/>  - After the first apply, to the `anyscale_cloud_id` output. Applying again labels the resources with the cloud ID.<br/>  - Before the first apply, if the cloud is already registered. Terraform then imports the cloud instead of creating one.<br/><br/>Keep it set afterwards. Every plan then checks that the token can see a cloud with this ID and name.<br/><br/>ex:<pre>anyscale_cloud_id = "cld_1234567890abcdef"</pre> | `string` | `null` | no |
| <a name="input_anyscale_deploy_env"></a> [anyscale\_deploy\_env](#input\_anyscale\_deploy\_env) | (Optional) Anyscale deploy environment. Used in resource names and tags. | `string` | `"production"` | no |
| <a name="input_labels"></a> [labels](#input\_labels) | (Optional) A map of labels to all resources that accept labels. | `map(string)` | <pre>{<br/>  "environment": "test",<br/>  "test": true<br/>}</pre> | no |

## Outputs

| Name | Description |
| ---- | ----------- |
| <a name="output_anyscale_cloud_id"></a> [anyscale\_cloud\_id](#output\_anyscale\_cloud\_id) | The ID of the registered Anyscale Cloud. After the first apply, set the anyscale\_cloud\_id variable to this value and apply again. |
| <a name="output_anyscale_cloud_name"></a> [anyscale\_cloud\_name](#output\_anyscale\_cloud\_name) | The name of the registered Anyscale Cloud. |
| <a name="output_vpc_id"></a> [vpc\_id](#output\_vpc\_id) | The ID of the VPC. |
<!-- END_TF_DOCS -->
