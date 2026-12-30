# anyscale-v2-vpc-shared example

This example builds the Google Cloud resources that an Anyscale Cloud runs on in a project that you already have, on a
Shared VPC that belongs to another project (the host project). It can also create the firewall policy in the host
project. The new resources share a common name (a standard prefix and a random suffix). The same apply registers the
cloud with the Anyscale provider.

## Warning: importing can replace a live cloud

If you already registered these resources with the Anyscale CLI, setting `anyscale_cloud_id` makes Terraform import that
cloud. This works only for an Anyscale Cloud on Google Cloud that runs on virtual machines, not on Kubernetes. **If the
live cloud differs from this configuration in any of these, applying deletes the live cloud and creates a new one:**

- the cloud provider (Google Cloud) or the compute stack (virtual machines)
- the region
- the Google Cloud project (`existing_project_id`)
- the workload identity provider
- the VPC (`existing_vpc_name`)
- the Shared VPC host project (`shared_vpc_project_id`; a live cloud that has none is replaced)
- the Memorystore instance (this example sets none, so a live cloud that has one is replaced)
- the private network flag (this example registers a public cloud)
- the service account that Anyscale signs in as (the access service account)

**Apply an import only when the plan says `1 to import` and `0 to destroy`.** If the plan says `forces replacement` or
`must be replaced`, stop, and make the configuration match the live cloud. A deleted cloud can't be restored. Follow
[If you already registered this cloud with the CLI](#if-you-already-registered-this-cloud-with-the-cli).

Changing `existing_project_id`, `shared_vpc_project_id`, `existing_vpc_name` or `anyscale_google_region` later also
replaces the cloud.

## What it builds

- Enabling Cloud APIs on the Project
- Cloud Storage Bucket - Standard
- IAM Roles
- VPC Firewall, in the host project (optional)
- FileStore (with the `PRIVATE_SERVICE_ACCESS` network connect mode)
- An Anyscale Cloud that uses the resources above

## Before you start

You need:

- Terraform 1.9.0 or later, or OpenTofu 1.9.0 or later. The commands below use `terraform`; `tofu` works the same.
- Google Cloud credentials that the Google provider can read, for example from `gcloud auth application-default login`,
  with permission to create these resources in the existing project, and the firewall policy in the host project.
- A host project that has:
  - a VPC and a subnet, shared with the second project
  - the Service Networking API enabled
  - Private Service Access configured on the VPC, for FileStore: an allocated IP range and a private connection to
    services. See the [Google
    documentation](https://cloud.google.com/filestore/docs/shared-vpc#enable_private_service_access_on_the_network).
- A second project for the Anyscale resources, with the Service Networking API enabled.
- An Anyscale token. Install the Anyscale CLI and run `anyscale login`, which writes the token file the provider
  reads, or export `ANYSCALE_CLI_TOKEN`. Don't put the token in a `.tf` or `.tfvars` file.

**The token chooses the Anyscale organization that can use these resources.** The example reads the organization ID from
the token and lets only that organization sign in to the Google Cloud project. If you later plan with a token for another
organization, the plan changes the workload identity provider's `attribute_condition`. Applying it would lock out the
organization that owns the cloud. Once `anyscale_cloud_id` is set, a normal plan or apply stops with an error instead.
**Destroy has no such protection**: with the wrong token, a plain `terraform destroy` can delete the Google Cloud
resources and leave the cloud behind. Delete in two steps, as in [Delete the cloud](#delete-the-cloud).

## Create the cloud

These steps create a new cloud and new Google Cloud resources.

1. In a checkout of this repository, change to `examples/anyscale-v2-vpc-shared`, and create a `terraform.tfvars` file:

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

   `anyscale_cloud_name` is the cloud's name, and it can't be changed later. Choose a name that no other cloud in your
   organization uses. `shared_vpc_project_id`, `existing_vpc_name` and `existing_vpc_subnet_name` are all needed, and
   the subnet must be in `anyscale_google_region`. Set `customer_ingress_cidr_ranges` to the addresses that need to
   reach your clusters.

   To use a firewall policy that you already have, see [Without the firewall](#without-the-firewall).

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

4. In the host project, grant the Anyscale access service account the Compute Network User role
   (`roles/compute.networkUser`), before you run workloads. Terraform doesn't do this. The account is the
   `controlplane_service_account_email` that this command shows:

   ```sh
   terraform state show anyscale_cloud.this
   ```

### Without the firewall

By default, the example creates a firewall policy in the host project and associates it with the VPC. If the VPC already
has one, set:

```hcl
enable_anyscale_vpc_firewall  = false
existing_firewall_policy_name = "my-firewall-policy"
```

Always give the name. Without it, Terraform sends no firewall policy to Anyscale. That hasn't been tested with a new
cloud, and Anyscale might reject it. `anyscale cloud verify` also reports the firewall policy as failed. You can add the
name later, and the cloud is updated in place. The name itself doesn't open or close any port.

In both cases Terraform doesn't check the VPC's rules, and the apply can succeed when clusters can't work. The VPC must
allow:

- all egress
- all ingress from the subnet's own range
- TCP 443 from the addresses that need to reach your clusters, and TCP 22 if they use SSH
- for Anyscale services, TCP 8000 from Google Cloud's health checks, `35.191.0.0/16` and `130.211.0.0/22`. Anyscale
  can't add this rule in a host project.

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
these Google Cloud resources. If the plan would create the service accounts or bucket, or add a cloud, stop and check
the workspace, state and inputs.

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

   If `enable_anyscale_vpc_firewall` is `false`, also set `existing_firewall_policy_name` in `terraform.tfvars` to the
   policy that the cloud was registered with. Otherwise the apply removes the policy from the cloud's settings.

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
and it also applies to a cloud that you imported. The existing projects, VPC and subnet stay. Until the cloud is gone,
keep them, and keep the access service account's role in the host project.

**Don't run `terraform destroy` alone: it skips the check in step 3.** If Terraform wrongly counts the cloud as deleted,
the same run deletes the firewall and Anyscale's way to sign in while the cloud still exists.

1. Delete the cloud's services, stop its workloads, and back up anything you need from the bucket. Deleting a service
   can leave its load balancer behind; deleting the cloud removes it.

   Note the `controlplane_service_account_email` that `terraform state show anyscale_cloud.this` shows. You need it in
   step 4, when the cloud is no longer in the state.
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
4. In the host project, remove the Compute Network User role that you granted to that account for this deployment.
   Remove only that grant.
5. Empty the bucket, then delete the Google Cloud resources:

   ```sh
   terraform destroy
   ```

   This deletes the firewall policy if this example created it. A policy that you already had stays.

6. Remove `anyscale_cloud_id` from `terraform.tfvars` before you use this configuration again.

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

Anyscale then can't sign in, so the cloud can't be deleted cleanly.

If the Terraform state is gone too, stop and contact Anyscale support.

If the state still exists, restore the pool and its provider. Google Cloud keeps them for 30 days after they are
deleted:

```sh
gcloud iam workload-identity-pools undelete <pool ID> --location=global --project=<project ID>
gcloud iam workload-identity-pools providers undelete <provider ID> \
  --workload-identity-pool=<pool ID> --location=global --project=<project ID>
```

The first command can restore the provider too; the second then has nothing to do. If Terraform deleted them, import them
back into the state:

```sh
terraform import \
  'module.google_anyscale_v2_vpc_shared.module.google_anyscale_iam.google_iam_workload_identity_pool.anyscale_pool[0]' \
  projects/<project ID>/locations/global/workloadIdentityPools/<pool ID>
terraform import \
  'module.google_anyscale_v2_vpc_shared.module.google_anyscale_iam.google_iam_workload_identity_pool_provider.anyscale_pool[0]' \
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
| <a name="input_anyscale_cloud_name"></a> [anyscale\_cloud\_name](#input\_anyscale\_cloud\_name) | (Required) The name of the Anyscale Cloud to register. It can't be changed later.<br/><br/>If you already registered these resources with the Anyscale CLI, use that cloud's name and also set<br/>`anyscale_cloud_id`. Otherwise Terraform takes over the cloud, or registers a second one if the name is different.<br/><br/>ex:<pre>anyscale_cloud_name = "my-anyscale-cloud"</pre> | `string` | n/a | yes |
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
