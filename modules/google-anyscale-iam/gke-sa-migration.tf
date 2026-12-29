# Terraform loads this file; OpenTofu loads gke-sa-migration.tofu, which has
# the same name, instead. Both exist because OpenTofu 1.9.0 rejects `lifecycle`
# inside a `removed` block ("Blocks of type \"lifecycle\" are not expected
# here") and this module supports OpenTofu 1.9.0, while Terraform needs
# `destroy = false` to keep the object. The two files must stay in step until a
# major version.
#
# Without this block, an upgrade from a version that still had the binding
# would destroy that binding, and destroying it removes the whole role from the
# project policy, taking the cluster node service account's grant and any
# member granted outside this module with it.
#
# Not covered: a `terraform destroy`, or removing the module, before one normal
# apply on this version still deletes the old bindings and so the whole roles.
# A role dropped from the list in the same apply stays granted in the project.
removed {
  from = google_project_iam_binding.gke_cluster_service_account

  lifecycle {
    destroy = false
  }
}
