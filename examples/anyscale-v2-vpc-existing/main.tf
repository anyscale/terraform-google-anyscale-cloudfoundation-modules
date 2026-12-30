# ---------------------------------------------------------------------------------------------------------------------
# Create core Anyscale v2 Stack resources in Google Cloud within an existing project and VPC,
# and register them as an Anyscale Cloud
#   Creates a v2 stack including
#     - Enabling Cloud APIs on the Project
#     - Cloud Storage Bucket
#     - IAM Roles
#     - FileStore (Standard)
#     - The Anyscale Cloud that uses them (see cloud.tf)
#   This does NOT create a project, VPC, subnet or firewall policy.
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

}

module "google_anyscale_v2_vpc_existing" {
  source = "../.."
  labels = local.full_labels

  anyscale_deploy_env      = var.anyscale_deploy_env
  anyscale_cloud_id        = var.anyscale_cloud_id
  anyscale_organization_id = data.anyscale_organization.current.id

  common_prefix   = "tf-existingvpc-"
  use_common_name = true

  # Project Related
  existing_project_id = var.existing_project_id

  # VPC Related
  existing_vpc_name        = var.existing_vpc_name
  existing_vpc_subnet_name = var.existing_vpc_subnet_name

  # Firewall Related
  enable_anyscale_vpc_firewall = false

  # Cloud Storage (Bucket) Related
  anyscale_bucket_location = "US"

  # Filestore Related
  anyscale_filestore_network_conect_mode = "PRIVATE_SERVICE_ACCESS" # Optional: Determines the network connect mode for the Filestore instance.
}
