# ---------------------------------------------------------------------------------------------------------------------
# Create core Anyscale v2 Stack resources in Google Cloud within an existing project and Shared VPC,
# and register them as an Anyscale Cloud
#   Creates a v2 stack including
#     - Enabling Cloud APIs on the Project
#     - Cloud Storage Bucket
#     - IAM Roles
#     - VPC Firewall, in the Shared VPC host project (optional)
#     - FileStore (Standard)
#     - The Anyscale Cloud that uses them (see cloud.tf)
#   This does NOT create a project, VPC or subnet.
#
#   After the first apply, set anyscale_cloud_id to the anyscale_cloud_id output and apply
#   again: it labels the resources with the cloud ID and checks that ID on every plan.
# ---------------------------------------------------------------------------------------------------------------------
locals {
  full_labels = merge(tomap({
    anyscale-cloud-id           = var.anyscale_cloud_id,
    anyscale-deploy-environment = var.anyscale_deploy_env
    }),
    var.labels
  )

  # The firewall is attached to the VPC by its ID. Null unless both parts are set, because a null in a template is an error.
  existing_vpc_id = var.shared_vpc_project_id != null && var.existing_vpc_name != null ? "projects/${var.shared_vpc_project_id}/global/networks/${var.existing_vpc_name}" : null

  # The policy this module creates, or else the existing one. Null when there is neither, so the cloud is registered without one.
  firewall_policy_name = try(coalesce(module.google_anyscale_v2_vpc_shared.vpc_firewall_policy_name, var.existing_firewall_policy_name), null)
}

module "google_anyscale_v2_vpc_shared" {
  source = "../.."
  labels = local.full_labels

  anyscale_deploy_env      = var.anyscale_deploy_env
  anyscale_cloud_id        = var.anyscale_cloud_id
  anyscale_organization_id = data.anyscale_organization.current.id

  common_prefix   = "tf-sharedvpc-"
  use_common_name = true

  # Project Related
  existing_project_id = var.existing_project_id

  # VPC Related
  existing_vpc_name        = var.existing_vpc_name
  existing_vpc_id          = local.existing_vpc_id
  existing_vpc_subnet_name = var.existing_vpc_subnet_name
  shared_vpc_project_id    = var.shared_vpc_project_id

  # Firewall Related
  enable_anyscale_vpc_firewall = var.enable_anyscale_vpc_firewall # determines if a new firewall is created

  anyscale_vpc_firewall_allow_access_from_cidrs = var.customer_ingress_cidr_ranges # determines what cidr ranges to allow access from

  # Cloud Storage (Bucket) Related
  anyscale_bucket_location = "US"

  # Filestore Related
  anyscale_filestore_network_conect_mode = "PRIVATE_SERVICE_ACCESS"
}
