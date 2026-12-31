check "deprecated" {
  assert {
    condition     = !var.module_enabled
    error_message = "The google-anyscale-gke sub-module is deprecated and will be removed in a later release. Before you upgrade to that release or delete this module block, read https://github.com/anyscale/terraform-google-anyscale-cloudfoundation-modules/blob/main/modules/google-anyscale-gke/README.md#if-you-already-use-this-sub-module: deleting the block plans to destroy your cluster."
  }
}
