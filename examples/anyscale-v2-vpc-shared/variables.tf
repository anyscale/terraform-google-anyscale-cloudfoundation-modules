# ---------------------------------------------------------------------------------------------------------------------
# ENVIRONMENT VARIABLES
# Define these secrets as environment variables
# ---------------------------------------------------------------------------------------------------------------------

# ANYSCALE_CLI_TOKEN (not needed after `anyscale login`)

# ---------------------------------------------------------------------------------------------------------------------
# REQUIRED VARIABLES
# These variables must be set when using this module.
# ---------------------------------------------------------------------------------------------------------------------
variable "anyscale_google_region" {
  description = "(Required) Google region to deploy Anyscale resources."
  type        = string
}
variable "anyscale_google_zone" {
  description = "(Required) Google zone to deploy Anyscale resources."
  type        = string
}

variable "anyscale_cloud_name" {
  description = <<-EOF
    (Required) The name of the Anyscale Cloud to register. It can't be changed later.

    If you already registered these resources with the Anyscale CLI, use that cloud's name and also set
    `anyscale_cloud_id`. Otherwise Terraform takes over the cloud, or registers a second one if the name is different.

    ex:
    ```
    anyscale_cloud_name = "my-anyscale-cloud"
    ```
  EOF
  type        = string
}

# Project Related Required Variables
variable "existing_project_id" {
  description = <<-EOT
    (Required) Google project ID to deploy Anyscale resources.

    ex:
    ```
    existing_project_id = "anyscale-project"
    ```
  EOT
  type        = string
  # With null, the module would create a new project.
  nullable = false
}

variable "existing_vpc_name" {
  description = <<-EOT
    (Required) An existing VPC Name.

    If provided, this module will skip creating a new VPC with the Anyscale VPC module.
    An existing VPC Subnet Name (`existing_vpc_subnet_name`) is also required if this is provided.

    ex:
    ```
    existing_vpc_name = "anyscale-vpc"
    ```
  EOT
  type        = string
  default     = null
}

variable "existing_vpc_subnet_name" {
  description = <<-EOT
    (Required) Existing subnet name to create Anyscale resources in.

    If provided, this will skip creating resources with the Anyscale VPC module.
    An existing VPC Name (`existing_vpc_name`) is also required if this is provided.

    ex:
    ```
    existing_vpc_subnet_name = "anyscale-subnet"
    ```
  EOT
  type        = string
  default     = null
}

variable "shared_vpc_project_id" {
  description = <<-EOT
    (Required) Google project ID for the Shared VPC.

    If provided, the firewall resources will be created in the Shared VPC Project.

    An existing VPC Name (`existing_vpc_name`) and existing Subnet Name (`existing_vpc_subnet_name`) are also required when this is provided.

    ex:
    ```
    shared_vpc_project_id = "anyscale-vpc"
    ```
  EOT
  type        = string
  default     = null
}

variable "customer_ingress_cidr_ranges" {
  description = <<-EOT
    The IPv4 CIDR blocks that allows access Anyscale clusters.
    These are added to the firewall and allows port 443 (https) and 22 (ssh) access.
    ex: `52.1.1.23/32,10.1.0.0/16'
  EOT
  type        = string
}

# ------------------------------------------------------------------------------
# OPTIONAL PARAMETERS
# These variables have defaults, but may be overridden.
# ------------------------------------------------------------------------------
variable "anyscale_deploy_env" {
  description = "(Optional) Anyscale deploy environment. Used in resource names and tags."
  type        = string
  validation {
    condition = (
      var.anyscale_deploy_env == "production" || var.anyscale_deploy_env == "development" || var.anyscale_deploy_env == "test"
    )
    error_message = "The anyscale_deploy_env only allows `production`, `test`, or `development`"
  }
  default = "production"
}

variable "anyscale_cloud_id" {
  description = <<-EOF
    (Optional) The ID of the Anyscale Cloud, once it exists.

    Set this in two cases:
      - After the first apply, to the `anyscale_cloud_id` output. Applying again labels the resources with the cloud ID.
      - Before the first apply, if the cloud is already registered. Terraform then imports the cloud instead of creating one.

    Keep it set afterwards. Every plan then checks that the token can see a cloud with this ID and name.

    ex:
    ```
    anyscale_cloud_id = "cld_1234567890abcdef"
    ```
  EOF
  type        = string
  default     = null
  validation {
    condition = (
      var.anyscale_cloud_id == null ? true : (
        length(var.anyscale_cloud_id) > 4 &&
        substr(var.anyscale_cloud_id, 0, 4) == "cld_"
      )
    )
    error_message = "The anyscale_cloud_id value must start with \"cld_\"."
  }
}

variable "labels" {
  description = "(Optional) A map of labels to all resources that accept labels."
  type        = map(string)
  default = {
    "test" : true,
    "environment" : "test"
  }
}

variable "enable_anyscale_vpc_firewall" {
  description = <<-EOT
    (Optional) Determines if the Anyscale VPC Firewall is created.

    ex:
    ```
    enable_anyscale_vpc_firewall = true
    ```
  EOT
  type        = bool
  default     = true
}

variable "existing_firewall_policy_name" {
  description = <<-EOT
    (Optional) The name of an existing firewall policy in the Shared VPC project.

    Used only to register the Anyscale Cloud, and only when `enable_anyscale_vpc_firewall` is `false`. The policy must be associated with the VPC.
    Set it if you turn the firewall off. With `null`, Terraform sends no firewall policy to Anyscale, which might reject a new cloud without one. The VPC still needs the firewall rules listed in the README.

    ex:
    ```
    existing_firewall_policy_name = "anyscale-firewall-policy"
    ```
  EOT
  type        = string
  default     = null
}
