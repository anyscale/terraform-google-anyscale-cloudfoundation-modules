<!-- The Terraform Registry puts every image on its own line unless it has this inline style. -->
<p>
  <a href="https://github.com/anyscale/terraform-google-anyscale-cloudfoundation-modules/actions"><img style="display:inline" alt="Build Status" src="https://img.shields.io/github/actions/workflow/status/anyscale/terraform-google-anyscale-cloudfoundation-modules/main.yml?style=for-the-badge"></a>
  <a href="https://github.com/hashicorp/terraform/releases"><img style="display:inline" alt="Terraform Version" src="https://img.shields.io/badge/terraform-1.9.x+%20-623CE4.svg?logo=terraform&amp;style=for-the-badge&amp;labelColor=DDDDDD"></a>
  <a href="https://github.com/terraform-providers/terraform-provider-google/releases"><img style="display:inline" alt="Google &gt;= 5.43, &lt; 7.0" src="https://img.shields.io/badge/Google-%3E%3D%205.43%2C%20%3C%207.0-F8991D.svg?logo=terraform&amp;style=for-the-badge&amp;labelColor=DDDDDD"></a>
</p>

# google-anyscale-gke

> **Deprecated:** this sub-module will be removed in a later release. For a new cluster, use [gke-new_cluster](https://github.com/anyscale/terraform-kubernetes-anyscale-foundation-modules/tree/main/examples/gcp/gke-new_cluster). For a cluster you already have, use [gke-existing_cluster](https://github.com/anyscale/terraform-kubernetes-anyscale-foundation-modules/tree/main/examples/gcp/gke-existing_cluster). If you already use this sub-module, see [If you already use this sub-module](#if-you-already-use-this-sub-module).

This sub-module provides an opinionated method for creating a GKE cluster for the Anyscale Platform.

## If you already use this sub-module

`gke-existing_cluster` sets up Anyscale on a GKE cluster that is managed elsewhere; `gke-new_cluster` creates a new cluster, so it would build a second one. Deleting the module block on its own plans to destroy the cluster.

- **Pin the module version to stay as you are.** Set `version` to the release you use now, for example `version = "0.29.0"` (or `?ref=v0.29.0` for a Git source). Older releases remain available on the Terraform Registry.
- **Copy the sub-module's code into your configuration.** Copy `modules/google-anyscale-gke` from the release you use now (for example v0.29.0) into your repository, then change only the module block's source to `source = "./modules/google-anyscale-gke"` and remove its `version` line; keep the same module block name, so the resource addresses stay the same. Run `terraform init` and `terraform plan`, and check that the plan shows no changes.
- **Stop managing the cluster in Terraform.** In the same configuration as the module block, replace that block, and anything that uses its outputs, with the following, putting your module block's name in place of `gke` in `from`:
  ```hcl
  removed {
    from = module.gke
    lifecycle {
      destroy = false
    }
  }
  ```
  Apply only if the plan lists the cluster as no longer managed and shows "0 to destroy". Terraform needs `lifecycle`; without it the cluster is destroyed. OpenTofu 1.9 needs `lifecycle` left out (it keeps the cluster); OpenTofu 1.10 and later accepts the block as written.

<!-- BEGIN_TF_DOCS -->
## Requirements

| Name | Version |
| ---- | ------- |
| <a name="requirement_terraform"></a> [terraform](#requirement\_terraform) | >= 1.9.0 |
| <a name="requirement_google"></a> [google](#requirement\_google) | >= 5.43, < 7.0 |
| <a name="requirement_random"></a> [random](#requirement\_random) | ~> 3.0 |

## Providers

| Name | Version |
| ---- | ------- |
| <a name="provider_google"></a> [google](#provider\_google) | >= 5.43, < 7.0 |
| <a name="provider_random"></a> [random](#provider\_random) | ~> 3.0 |

## Modules

No modules.

## Resources

| Name | Type |
| ---- | ---- |
| [google_container_cluster.anyscale_dataplane_autopilot](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/container_cluster) | resource |
| [google_container_cluster.anyscale_dataplane_standard](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/container_cluster) | resource |
| [random_id.random_char_suffix](https://registry.terraform.io/providers/hashicorp/random/latest/docs/resources/id) | resource |
| [random_shuffle.available_zones](https://registry.terraform.io/providers/hashicorp/random/latest/docs/resources/shuffle) | resource |
| [google_client_config.current](https://registry.terraform.io/providers/hashicorp/google/latest/docs/data-sources/client_config) | data source |
| [google_compute_zones.available](https://registry.terraform.io/providers/hashicorp/google/latest/docs/data-sources/compute_zones) | data source |
| [google_container_engine_versions.region](https://registry.terraform.io/providers/hashicorp/google/latest/docs/data-sources/container_engine_versions) | data source |
| [google_container_engine_versions.zone](https://registry.terraform.io/providers/hashicorp/google/latest/docs/data-sources/container_engine_versions) | data source |

## Inputs

| Name | Description | Type | Default | Required |
| ---- | ----------- | ---- | ------- | :------: |
| <a name="input_anyscale_project_id"></a> [anyscale\_project\_id](#input\_anyscale\_project\_id) | (Required) The ID of the project to create the resource in. If not provided, the provider project is used.<br/><br/>ex:<pre>anyscale_project_id = "my-project-id-142323"</pre> | `string` | n/a | yes |
| <a name="input_gke_cluster_vpc"></a> [gke\_cluster\_vpc](#input\_gke\_cluster\_vpc) | (Required) The name of the VPC to which the filestore is attached.<br/><br/>ex:<pre>gke_cluster_vpc = "projects/anyscale-project/global/networks/anyscale-network"</pre> | `string` | n/a | yes |
| <a name="input_additional_ip_range_names_pods"></a> [additional\_ip\_range\_names\_pods](#input\_additional\_ip\_range\_names\_pods) | List of _names_ of the additional secondary subnet ip ranges to use for pods<br/>in the Anyscale GKE cluster.<br/><br/>ex:<pre>additional_ip_range_names_pods = ["anyscale-pods-2", "anyscale-pods-3"]</pre> | `list(string)` | `[]` | no |
| <a name="input_anyscale_cloud_id"></a> [anyscale\_cloud\_id](#input\_anyscale\_cloud\_id) | (Optional) Anyscale Cloud ID<br/><br/>ex:<pre>anyscale_cloud_id = "cld_1234567890"</pre> | `string` | `null` | no |
| <a name="input_default_node_pool_initial_node_count"></a> [default\_node\_pool\_initial\_node\_count](#input\_default\_node\_pool\_initial\_node\_count) | (Optional) The number of nodes to create in this cluster's default node pool.<br/><br/>Required, even if `remove_default_node_pool` is set.<br/><br/>ex:<pre>default_node_pool_initial_node_count = 3</pre> | `number` | `1` | no |
| <a name="input_deletion_protection"></a> [deletion\_protection](#input\_deletion\_protection) | (Optional) Determines whether or not to allow Terraform to destroy the cluster.<br/><br/>If set to `true`, the cluster cannot be deleted.<br/><br/>ex:<pre>deletion_protection = true</pre> | `bool` | `true` | no |
| <a name="input_enable_binary_authorization"></a> [enable\_binary\_authorization](#input\_enable\_binary\_authorization) | (Optional) Determines if binary authorization is enabled for the Anyscale GKE cluster.<br/><br/>ex:<pre>enable_binary_authorization = true</pre> | `bool` | `false` | no |
| <a name="input_enable_client_certificate"></a> [enable\_client\_certificate](#input\_enable\_client\_certificate) | (Optional) Determines if client certificate is enabled for the Anyscale GKE cluster.<br/><br/>Warning: Changing this is a destructive operation that will force your cluster to be recreated.<br/><br/>ex:<pre>enable_client_certificate = true</pre> | `bool` | `false` | no |
| <a name="input_enable_private_endpoint"></a> [enable\_private\_endpoint](#input\_enable\_private\_endpoint) | (Optional) Determines if the Anyscale GKE cluster has a private endpoint.<br/><br/>If set to `true`, the cluster will have a private endpoint.<br/><br/>ex:<pre>enable_private_endpoint = true</pre> | `bool` | `false` | no |
| <a name="input_enable_private_nodes"></a> [enable\_private\_nodes](#input\_enable\_private\_nodes) | (Optional) Determines if the Anyscale GKE nodes are private.<br/><br/>If set to `true`, the cluster will be private.<br/><br/>ex:<pre>enable_private_nodes = true</pre> | `bool` | `false` | no |
| <a name="input_enable_random_name_suffix"></a> [enable\_random\_name\_suffix](#input\_enable\_random\_name\_suffix) | (Optional) Determines if a suffix of random characters will be added to the Anyscale resources.<br/><br/>ex:<pre>enable_random_name_suffix = true</pre> | `bool` | `true` | no |
| <a name="input_enable_tpu"></a> [enable\_tpu](#input\_enable\_tpu) | (Optional) Determines if a TPU will be enabled with the Anyscale GKE cluster.<br/><br/>ex:<pre>enable_tpu = true</pre> | `bool` | `false` | no |
| <a name="input_gke_autoscaling_config"></a> [gke\_autoscaling\_config](#input\_gke\_autoscaling\_config) | (Optional) The autoscaling configuration for the Anyscale GKE cluster.<br/><br/>ex:<pre>gke_autoscaling_config = {<br/>  enabled       = true<br/>  min_cpu_cores = 0<br/>  max_cpu_cores = 1000000000<br/>  min_memory_gb = 0<br/>  max_memory_gb = 1000000000<br/>  gpu_resources = [<br/>    {<br/>      resource_type = "nvidia-tesla-t4"<br/>      minimum       = 0<br/>      maximum       = 64<br/>    }<br/>  ]<br/>  auto_repair             = true<br/>  auto_upgrade            = true<br/>  disk_size_gb            = 500<br/>  disk_type               = "pd-balanced"<br/>  image_type              = "COS_CONTAINERD"<br/>  autoscaling_profile     = "BALANCED"<br/>  upgrade_strategy        = "BLUE_GREEN"<br/>  max_surge               = 1<br/>  max_unavailable         = 0<br/>  node_pool_soak_duration = 30m<br/>  batch_soak_duration     = 30m<br/>  batch_percentage        = 100<br/>  batch_node_count        = 1<br/>  secure_boot_enabled          = true<br/>  integrity_monitoring_enabled = true<br/>}</pre> | <pre>object({<br/>    enabled                      = bool<br/>    min_cpu_cores                = number<br/>    max_cpu_cores                = number<br/>    min_memory_gb                = number<br/>    max_memory_gb                = number<br/>    gpu_resources                = list(object({ resource_type = string, minimum = number, maximum = number }))<br/>    auto_repair                  = optional(bool, true)<br/>    auto_upgrade                 = optional(bool, true)<br/>    disk_size_gb                 = optional(number, 500)<br/>    disk_type                    = optional(string, "pd-balanced")<br/>    image_type                   = optional(string, "COS_CONTAINERD")<br/>    autoscaling_profile          = optional(string, "BALANCED")<br/>    upgrade_strategy             = optional(string, "SURGE")<br/>    max_surge                    = optional(number, 1)<br/>    max_unavailable              = optional(number, 0)<br/>    node_pool_soak_duration      = optional(string, null)<br/>    batch_soak_duration          = optional(string, null)<br/>    batch_percentage             = optional(number)<br/>    batch_node_count             = optional(number)<br/>    secure_boot_enabled          = optional(bool, true)<br/>    integrity_monitoring_enabled = optional(bool, true)<br/>  })</pre> | <pre>{<br/>  "enabled": true,<br/>  "gpu_resources": [<br/>    {<br/>      "maximum": 64,<br/>      "minimum": 0,<br/>      "resource_type": "nvidia-tesla-t4"<br/>    }<br/>  ],<br/>  "max_cpu_cores": 1000000000,<br/>  "max_memory_gb": 1000000000,<br/>  "min_cpu_cores": 0,<br/>  "min_memory_gb": 0<br/>}</pre> | no |
| <a name="input_gke_cluster_description"></a> [gke\_cluster\_description](#input\_gke\_cluster\_description) | (Optional) The description of the Anyscale GKE cluster to create.<br/><br/>ex:<pre>gke_cluster_description = "Anyscale GKE Cluster"</pre> | `string` | `"Anyscale GKE Cluster"` | no |
| <a name="input_gke_cluster_gcp_iam_service_account"></a> [gke\_cluster\_gcp\_iam\_service\_account](#input\_gke\_cluster\_gcp\_iam\_service\_account) | (Optional) The GCP Service Account that will be used by the GKE Cluster when configured with Autoscaling enabled.<br/><br/>ex:<pre>gke_cluster_gcp_iam_service_account = "anyscale-cluster@anyscale-example-gke.iam.gserviceaccount.com"</pre> | `string` | `null` | no |
| <a name="input_gke_cluster_ipv4_cidr"></a> [gke\_cluster\_ipv4\_cidr](#input\_gke\_cluster\_ipv4\_cidr) | (Optional) The IP range for the Anyscale GKE cluster.<br/><br/>One of `gke_cluster_ipv4_cidr` or `ip_range_name_pods` must be set.<br/><br/>ex:<pre>gke_cluster_ipv4_cidr = "10.0.2.0/24"</pre> | `string` | `null` | no |
| <a name="input_gke_cluster_name"></a> [gke\_cluster\_name](#input\_gke\_cluster\_name) | (Optional) The name of the Anyscale GKE cluster to create.<br/>Conflicts with `anyscale_gke_cluster_name_prefix`.<br/>Must be unique within a project.<br/><br/>ex:<pre>gke_cluster_name = "anyscale-gke-cluster"</pre> | `string` | `null` | no |
| <a name="input_gke_cluster_name_prefix"></a> [gke\_cluster\_name\_prefix](#input\_gke\_cluster\_name\_prefix) | (Optional) The prefix of the Anyscale GKE cluster to create.<br/>Conflicts `with anyscale_gke_cluster_name`.<br/><br/>Because it is the prefix, it can end in a hyphen as it will have a random suffix appended to it.<br/><br/>ex:<pre>anyscale_gke_cluster_name_prefix = "anyscale-gke-cluster-"</pre> | `string` | `"anyscale-gke-cluster-"` | no |
| <a name="input_gke_cluster_subnet"></a> [gke\_cluster\_subnet](#input\_gke\_cluster\_subnet) | (Optional) The name of the subnet to which the filestore is attached.<br/><br/>ex:<pre>gke_cluster_subnet = "projects/anyscale-project/regions/us-central1/subnetworks/anyscale-subnet"</pre> | `string` | `null` | no |
| <a name="input_gke_cluster_type"></a> [gke\_cluster\_type](#input\_gke\_cluster\_type) | (Optional) The type of the GKE cluster to create.<br/><br/>Accepted values are `standard` and `autopilot`.<br/><br/>ex:<pre>gke_cluster_type = "standard"</pre> | `string` | `"standard"` | no |
| <a name="input_gke_network_policy"></a> [gke\_network\_policy](#input\_gke\_network\_policy) | (Optional) The network policy for the Anyscale GKE cluster.<br/><br/>ex:<pre>gke_network_policy = {<br/>  enabled  = true<br/>  provider = "CALICO"<br/>}</pre> | <pre>object({<br/>    enabled  = bool<br/>    provider = string<br/>  })</pre> | `null` | no |
| <a name="input_gke_region"></a> [gke\_region](#input\_gke\_region) | (Optional) The region of the Anyscale GKE cluster to create.<br/><br/>Must be provided if `regional_cluster` is set to `true`.<br/><br/>ex:<pre>gke_location = "us-central1"</pre> | `string` | `null` | no |
| <a name="input_gke_services_range_cidr"></a> [gke\_services\_range\_cidr](#input\_gke\_services\_range\_cidr) | (Required) The IP range for the services in the Anyscale GKE cluster.<br/><br/>One of `gke_services_range_cidr` or `ip_range_name_services` must be set.<br/><br/>ex:<pre>gke_services_range_cidr = "10.0.1.0/24"</pre> | `string` | `null` | no |
| <a name="input_gke_zones"></a> [gke\_zones](#input\_gke\_zones) | (Optional) The zones to host the Anyscale GKE cluster in.<br/><br/>Must be provided if `regional_cluster` is set to `false`.<br/>Optional if `regional_cluster` is set to `true`.<br/><br/>ex:<pre>gke_zones = ["us-central1-a", "us-central1-b"]</pre> | `list(string)` | `[]` | no |
| <a name="input_google_region"></a> [google\_region](#input\_google\_region) | (Optional) The Google region in which all resources will be created. If not provided, the provider region is used.<br/><br/>ex:<pre>google_region = "us-central1"</pre> | `string` | `null` | no |
| <a name="input_google_zone"></a> [google\_zone](#input\_google\_zone) | (Optional) The Google zone in which all resources will be created. If not provided, the provider zone is used.<br/><br/>ex:<pre>google_zone = "us-central1"</pre> | `string` | `null` | no |
| <a name="input_ip_range_name_pods"></a> [ip\_range\_name\_pods](#input\_ip\_range\_name\_pods) | (Optional) The name of the secondary range for the pods in the Anyscale GKE cluster.<br/><br/>One of `ip_range_name_pods` or `gke_cluster_ipv4_cidr` must be set.<br/><br/>ex:<pre>ip_range_name_pods = "anyscale-pods"</pre> | `string` | `null` | no |
| <a name="input_ip_range_name_services"></a> [ip\_range\_name\_services](#input\_ip\_range\_name\_services) | (Optional) The name of the secondary range for the services in the Anyscale GKE cluster.<br/><br/>One of `ip_range_name_services` or `gke_services_range_cidr` must be set.<br/><br/>ex:<pre>ip_range_name_services = "anyscale-services"</pre> | `string` | `null` | no |
| <a name="input_kubernetes_release_channel"></a> [kubernetes\_release\_channel](#input\_kubernetes\_release\_channel) | (Optional) The release channel of this cluster.<br/><br/>Accepted values are `UNSPECIFIED`, `RAPID`, `REGULAR` and `STABLE`. Defaults to `REGULAR`."<br/><br/>ex:<pre>kubernetes_release_channel = "REGULAR"</pre> | `string` | `"REGULAR"` | no |
| <a name="input_kubernetes_version"></a> [kubernetes\_version](#input\_kubernetes\_version) | (Optional) The Kubernetes version.<br/><br/>If set to 'latest' it will pull latest available version in the selected region.<br/><br/>ex:<pre>kubernetes_version = "1.20.8-gke.900"</pre> | `string` | `"latest"` | no |
| <a name="input_labels"></a> [labels](#input\_labels) | (Optional) A map of labels to add to all resources that accept labels.<br/><br/>ex:<pre>labels = {<br/>  "test" : true,<br/>  "env"  : "test"<br/>}</pre> | `map(string)` | `{}` | no |
| <a name="input_maintenance_end_time"></a> [maintenance\_end\_time](#input\_maintenance\_end\_time) | (Optional) Time window specified for recurring maintenance operations in [RFC3339](https://datatracker.ietf.org/doc/html/rfc3339) format.<br/><br/>ex:<pre>maintenance_end_time = "2021-01-01T06:00:00Z"</pre> | `string` | `null` | no |
| <a name="input_maintenance_exclusions"></a> [maintenance\_exclusions](#input\_maintenance\_exclusions) | (Optional) List of maintenance exclusions.<br/><br/>A cluster can have up to three.<br/><br/>ex:<pre>maintenance_exclusions = [<br/>  {<br/>    name            = "maintenance-exclusion"<br/>    start_time      = "2021-01-01T05:00:00Z"<br/>    end_time        = "2021-01-01T06:00:00Z"<br/>    exclusion_scope = "ZONE"<br/>  }<br/>]</pre> | <pre>list(<br/>    object(<br/>      {<br/>        name            = string,<br/>        start_time      = string,<br/>        end_time        = string,<br/>        exclusion_scope = string<br/>      }<br/>    )<br/>  )</pre> | `[]` | no |
| <a name="input_maintenance_recurrence"></a> [maintenance\_recurrence](#input\_maintenance\_recurrence) | (Optional) Recurrence rule for the maintenance window in [RFC5545](https://datatracker.ietf.org/doc/html/rfc5545) format.<br/><br/>If provided, `maintenance_start_time` and `maintenance_end_time` must also be provided.<br/><br/>ex:<pre>maintenance_recurrence = "FREQ=WEEKLY;BYDAY=MO"</pre> | `string` | `null` | no |
| <a name="input_maintenance_start_time"></a> [maintenance\_start\_time](#input\_maintenance\_start\_time) | (Optional) Time window specified for recurring maintenance operations in [RFC3339](https://datatracker.ietf.org/doc/html/rfc3339) format.<br/><br/>ex:<pre>maintenance_start_time = "05:00"</pre> | `string` | `"03:00"` | no |
| <a name="input_master_authorized_networks"></a> [master\_authorized\_networks](#input\_master\_authorized\_networks) | (Optional) List of master authorized networks.<br/><br/>If none are provided, disallow external access (except the cluster node IPs, which GKE automatically whitelists).<br/><br/>ex:<pre>master_authorized_networks = [<br/>  {<br/>    cidr_block   = "32.0.0.1/32"<br/>    display_name = "my-authorized-network"<br/>  }<br/>]</pre> | `list(object({ cidr_block = string, display_name = string }))` | `[]` | no |
| <a name="input_module_enabled"></a> [module\_enabled](#input\_module\_enabled) | (Optional) Determines whether to create the resources inside this module.<br/><br/>ex:<pre>module_enabled = true</pre> | `bool` | `false` | no |
| <a name="input_random_char_length"></a> [random\_char\_length](#input\_random\_char\_length) | (Optional) Sets the length of random characters to be appended as a suffix.<br/>Depends on `enable_random_name_suffix` being set to `true`.<br/>Must be an even number, and must be at least 4.<br/><br/>ex:<pre>random_char_length = 4</pre> | `number` | `4` | no |
| <a name="input_regional_cluster"></a> [regional\_cluster](#input\_regional\_cluster) | (Optional) Determines if the Anyscale GKE cluster is regional or zonal.<br/><br/>If set to `true`, the cluster will be regional.<br/>If set to `false`, the cluster will be zonal.<br/><br/>ex:<pre>regional_cluster = true</pre> | `bool` | `true` | no |
| <a name="input_remove_default_node_pool"></a> [remove\_default\_node\_pool](#input\_remove\_default\_node\_pool) | (Optional) Determines if the default node pool will be removed from the Anyscale GKE cluster.<br/><br/>ex:<pre>remove_default_node_pool = true</pre> | `bool` | `true` | no |
| <a name="input_timeouts"></a> [timeouts](#input\_timeouts) | (Optional) Timeout for cluster operations.<br/><br/>ex:<pre>timeouts = {<br/>  create = "30m"<br/>  update = "30m"<br/>  delete = "30m"<br/>}</pre> | `map(string)` | `{}` | no |

## Outputs

| Name | Description |
| ---- | ----------- |
| <a name="output_anyscale_gke_cluster_endpoint"></a> [anyscale\_gke\_cluster\_endpoint](#output\_anyscale\_gke\_cluster\_endpoint) | Anyscale GKE Cluster endpoint |
| <a name="output_anyscale_gke_cluster_id"></a> [anyscale\_gke\_cluster\_id](#output\_anyscale\_gke\_cluster\_id) | Anyscale GKE Cluster ID |
| <a name="output_anyscale_gke_cluster_master_version"></a> [anyscale\_gke\_cluster\_master\_version](#output\_anyscale\_gke\_cluster\_master\_version) | Anyscale GKE Cluster master version |
| <a name="output_anyscale_gke_cluster_name"></a> [anyscale\_gke\_cluster\_name](#output\_anyscale\_gke\_cluster\_name) | Anyscale GKE Cluster name |
<!-- END_TF_DOCS -->
