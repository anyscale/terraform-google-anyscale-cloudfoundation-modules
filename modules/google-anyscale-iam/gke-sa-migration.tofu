# OpenTofu loads this file instead of gke-sa-migration.tf, which has the same
# name, because OpenTofu 1.9.0 rejects `lifecycle` inside a `removed` block.
# OpenTofu's `removed` block forgets the object rather than destroying it, so
# this is the same thing Terraform gets from `destroy = false` there. The two
# files must stay in step until a major version.
#
# Not covered: a `terraform destroy`, or removing the module, before one normal
# apply on this version still deletes the old bindings and so the whole roles.
# A role dropped from the list in the same apply stays granted in the project.
removed {
  from = google_project_iam_binding.gke_cluster_service_account
}
