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
  description = "(Required) Google project ID to deploy Anyscale resources."
  type        = string
  # With null, the module would create a new project.
  nullable = false
}

variable "customer_ingress_cidr_ranges" {
  description = <<-EOT
    The IPv4 CIDR blocks that allows access Anyscale clusters.
    These are added to the firewall and allows port 443 (https) and 22 (ssh) access.
    ex: `52.1.1.23/32,10.1.0.0/16'
  EOT
  type        = string
}

# Workload Identity Pool Related Required Variables
variable "existing_workload_identity_provider_name" {
  description = <<-EOT
    (Required) Existing Workload Identity Provider Name.

    The name of an existing Workload Identity Provider that you'd like to use. This can be in a different project.

    You can retrieve the name of an existing Workload Identity Provider by running the following command:
    ```
    gcloud iam workload-identity-pools providers list --location global --workload-identity-pool anyscale-access-pool
    ```

    ex:
    ```
    existing_workload_identity_provider_name = "projects/1234567890/locations/global/workloadIdentityPools/anyscale-access-pool/providers/anyscale-access-provider"
    ```
  EOT
  type        = string
  # With null, the module would create a new identity pool and provider.
  nullable = false
}


# ------------------------------------------------------------------------------
# OPTIONAL PARAMETERS
# These variables have defaults, but may be overridden.
# ------------------------------------------------------------------------------
variable "anyscale_deploy_env" {
  description = "(Required) Anyscale deploy environment. Used in resource names and tags."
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
