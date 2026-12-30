# ---------------------------------------------------------------------------------------------------------------------
# Register the resources from main.tf as an Anyscale Cloud
# ---------------------------------------------------------------------------------------------------------------------

# The organization that the Anyscale API token belongs to.
data "anyscale_organization" "current" {}

resource "anyscale_cloud" "this" {
  name           = var.anyscale_cloud_name
  cloud_provider = "GCP"
  compute_stack  = "VM"
  region         = var.anyscale_google_region

  # Clusters run in a private subnet, so users need a private route to them.
  is_private_cloud = true

  gcp_config {
    project_id = module.google_anyscale_v2_privatenetwork.project_id
    # The name holds the project number, which Anyscale needs. The module's
    # iam_workload_identity_provider_id output holds the project ID instead.
    provider_name                      = module.google_anyscale_v2_privatenetwork.iam_workload_identity_provider_name
    vpc_name                           = module.google_anyscale_v2_privatenetwork.vpc_name
    subnet_names                       = [module.google_anyscale_v2_privatenetwork.private_subnet_name]
    firewall_policy_names              = [module.google_anyscale_v2_privatenetwork.vpc_firewall_policy_name]
    controlplane_service_account_email = module.google_anyscale_v2_privatenetwork.iam_anyscale_access_service_acct_email
    dataplane_service_account_email    = module.google_anyscale_v2_privatenetwork.iam_anyscale_cluster_node_service_acct_email
    memorystore_instance_name          = module.google_anyscale_v2_privatenetwork.memorystore_id
    memorystore_endpoint               = "${module.google_anyscale_v2_privatenetwork.memorystore_host}:${module.google_anyscale_v2_privatenetwork.memorystore_port}"
  }

  object_storage {
    bucket_name = module.google_anyscale_v2_privatenetwork.cloudstorage_bucket_url
  }

  # The full Filestore path and the share name, as the Anyscale CLI registers them.
  file_storage {
    file_storage_id = module.google_anyscale_v2_privatenetwork.filestore_id
    mount_path      = module.google_anyscale_v2_privatenetwork.filestore_fileshare_name
    mount_targets   = [{ address = module.google_anyscale_v2_privatenetwork.filestore_ip_addresses[0] }]
  }

  # On destroy, Anyscale signs in through the identity pool and uses the access service
  # account to remove load balancers, so everything in the module must outlive the cloud.
  depends_on = [module.google_anyscale_v2_privatenetwork]

  lifecycle {
    # Anyscale doesn't return the endpoint, so an imported cloud has none in the Terraform
    # state. Without this, the next plan would replace the live cloud to add it.
    ignore_changes = [gcp_config.memorystore_endpoint]

    # A cloud ID that names a different cloud would label these resources with that
    # cloud's ID, so stop the plan instead.
    precondition {
      condition = (
        var.anyscale_cloud_id == null ? true : length([
          for cloud in data.anyscale_clouds.existing.clouds : cloud.id
          if cloud.id == var.anyscale_cloud_id && cloud.name == var.anyscale_cloud_name
        ]) == 1
      )
      error_message = "No cloud visible to this token has this anyscale_cloud_id and anyscale_cloud_name. Check both values, and check which organization the Anyscale token belongs to."
    }
  }
}

# If you set anyscale_cloud_id to a cloud that already exists, for example one registered
# with the Anyscale CLI, Terraform imports it instead of creating one. This does nothing
# once the cloud is in the Terraform state.
import {
  for_each = toset(var.anyscale_cloud_id == null ? [] : [var.anyscale_cloud_id])
  to       = anyscale_cloud.this
  id       = each.value
}

# Without anyscale_cloud_id, an apply takes over a cloud that has the same name. The plan
# shows that as a create, so this check warns about it. It can't warn about a cloud that
# uses these resources under another name, which an apply registers a second time.
data "anyscale_clouds" "existing" {}

check "cloud_not_already_registered" {
  assert {
    condition = var.anyscale_cloud_id != null || length([
      for cloud in data.anyscale_clouds.existing.clouds : cloud.id
      if cloud.name == var.anyscale_cloud_name
    ]) == 0
    error_message = "An Anyscale Cloud with this name already exists. Stop and check which Google Cloud resources it uses. If this configuration created it, set anyscale_cloud_id to the anyscale_cloud_id output. If you registered these same resources with the Anyscale CLI, follow the import steps in the README. For a separate cloud, choose a different name."
  }
}
