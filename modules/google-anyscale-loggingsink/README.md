<!-- The Terraform Registry puts every image on its own line unless it has this inline style. -->
<p>
  <a href="https://github.com/anyscale/terraform-google-anyscale-cloudfoundation-modules/actions"><img style="display:inline" alt="Build Status" src="https://img.shields.io/github/actions/workflow/status/anyscale/terraform-google-anyscale-cloudfoundation-modules/main.yml?style=for-the-badge"></a>
  <a href="https://github.com/hashicorp/terraform/releases"><img style="display:inline" alt="Terraform Version" src="https://img.shields.io/badge/terraform-1.9.x+%20-623CE4.svg?logo=terraform&amp;style=for-the-badge&amp;labelColor=DDDDDD"></a>
  <a href="https://github.com/terraform-providers/terraform-provider-google/releases"><img style="display:inline" alt="Google &gt;= 5.41, &lt; 7.0" src="https://img.shields.io/badge/Google-%3E%3D%205.41%2C%20%3C%207.0-F8991D.svg?logo=terraform&amp;style=for-the-badge&amp;labelColor=DDDDDD"></a>
</p>

# google-anyscale-loggingsink

This sub-module modifies the `_Default` logging sink to disable syslog logging. The sub-module should be used from the [root module](../../README.md).

<!-- BEGIN_TF_DOCS -->
## Requirements

| Name | Version |
| ---- | ------- |
| <a name="requirement_terraform"></a> [terraform](#requirement\_terraform) | >= 1.9.0 |
| <a name="requirement_google"></a> [google](#requirement\_google) | >= 5.41, < 7.0 |
| <a name="requirement_random"></a> [random](#requirement\_random) | ~> 3.0 |

## Providers

| Name | Version |
| ---- | ------- |
| <a name="provider_google"></a> [google](#provider\_google) | >= 5.41, < 7.0 |

## Modules

No modules.

## Resources

| Name | Type |
| ---- | ---- |
| [google_logging_project_sink.default](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/logging_project_sink) | resource |
| [google_client_config.current](https://registry.terraform.io/providers/hashicorp/google/latest/docs/data-sources/client_config) | data source |

## Inputs

| Name | Description | Type | Default | Required |
| ---- | ----------- | ---- | ------- | :------: |
| <a name="input_anyscale_project_id"></a> [anyscale\_project\_id](#input\_anyscale\_project\_id) | (Optional) The ID of the project to create the resource in.<br/><br/>If not provided, the provider project is used.<br/><br/>ex:<pre>anyscale_project_id = "my-project"</pre> | `string` | `null` | no |
| <a name="input_module_enabled"></a> [module\_enabled](#input\_module\_enabled) | (Optional) Determines whether to create the resources inside this module.<br/><br/>ex:<pre>module_enabled = true</pre> | `bool` | `true` | no |
| <a name="input_sink_destination"></a> [sink\_destination](#input\_sink\_destination) | (Optional) The destination for the sink.<br/><br/>ex:<pre>sink_destination = "pubsub.googleapis.com/projects/my-project/topics/my-topic"</pre> | `string` | `null` | no |
| <a name="input_sink_exclusion_filter"></a> [sink\_exclusion\_filter](#input\_sink\_exclusion\_filter) | (Optional) The exclusion filter for the sink. Matching log entries are not exported.<br/><br/>ex:<pre>sink_exclusion_filter = "resource.type=gce_instance AND logName=projects/example/logs/syslog"</pre> | `string` | `null` | no |

## Outputs

No outputs.
<!-- END_TF_DOCS -->
