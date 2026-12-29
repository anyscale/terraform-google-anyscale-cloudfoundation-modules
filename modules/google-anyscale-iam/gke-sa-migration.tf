# Forgets the old bindings without destroying them. Destroying a binding takes
# the role away from every account in the project.
#
# Terraform reads this file and OpenTofu reads gke-sa-migration.tofu instead,
# because OpenTofu 1.9.0 rejects `lifecycle` in a `removed` block. Keep the two
# in step, and remove them only in a major version.
removed {
  from = google_project_iam_binding.gke_cluster_service_account

  lifecycle {
    destroy = false
  }
}
