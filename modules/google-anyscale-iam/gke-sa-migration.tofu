# OpenTofu's version of gke-sa-migration.tf; see the comment there. OpenTofu
# forgets the old bindings without `lifecycle`. OpenTofu 1.10 and later warn that
# it is missing, but adding it would break 1.9.0.
removed {
  from = google_project_iam_binding.gke_cluster_service_account
}
