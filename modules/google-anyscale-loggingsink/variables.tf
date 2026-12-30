# ------------------------------------------------------------------------------
# REQUIRED PARAMETERS
# These variables must be set when using this module.
# ------------------------------------------------------------------------------


# ------------------------------------------------------------------------------
# OPTIONAL PARAMETERS
# These variables have defaults, but may be overridden.
# ------------------------------------------------------------------------------
variable "module_enabled" {
  description = <<-EOF
    (Optional) Determines whether to create the resources inside this module.

    ex:
    ```
    module_enabled = true
    ```
  EOF
  type        = bool
  default     = true
}

variable "anyscale_project_id" {
  description = <<-EOF
    (Optional) The ID of the project to create the resource in.

    If not provided, the provider project is used.

    ex:
    ```
    anyscale_project_id = "my-project"
    ```
  EOF
  type        = string
  default     = null
}


variable "sink_destination" {
  description = <<-EOF
    (Optional) The destination for the sink.

    ex:
    ```
    sink_destination = "pubsub.googleapis.com/projects/my-project/topics/my-topic"
    ```
  EOF
  type        = string
  default     = null
}

variable "sink_filter" {
  description = <<-EOF
    (Optional) The filter for the `_Default` sink. Only log entries that match it are routed to the sink's destination.

    The default is Google's built-in filter for this sink. It keeps Admin Activity, System Event, and Access Transparency audit logs out of `_Default`; Google already stores them in the `_Required` bucket, and a second copy in `_Default` can raise costs. Other audit logs, such as Data Access, still go to `_Default`.

    - A custom filter replaces the default. Include the default's text to keep those audit logs out.
    - Applying replaces whatever filter the sink has now, so some log entries can start arriving and others can stop. That filter can differ from the default even if nobody edited it, for example in an older project or where the organization or folder sets its own. To keep it, put it in this variable before you apply. The first plan shows only a new sink, not the filter it replaces.
    - `null` uses the default.
    - `""` removes the filter, so everything the exclusion filter doesn't match is routed. The first apply on a new install leaves the sink's current filter in place, built-in or custom. If there is one, the next plan shows its removal and a second apply removes it.

    ex:
    ```
    sink_filter = "severity>=ERROR"
    ```
  EOF
  type        = string
  nullable    = false
  default     = "NOT LOG_ID(\"cloudaudit.googleapis.com/activity\") AND NOT LOG_ID(\"externalaudit.googleapis.com/activity\") AND NOT LOG_ID(\"cloudaudit.googleapis.com/system_event\") AND NOT LOG_ID(\"externalaudit.googleapis.com/system_event\") AND NOT LOG_ID(\"cloudaudit.googleapis.com/access_transparency\") AND NOT LOG_ID(\"externalaudit.googleapis.com/access_transparency\")"
}

variable "sink_exclusion_filter" {
  description = <<-EOF
    (Optional) The exclusion filter for the sink. Matching log entries are not exported.

    ex:
    ```
    sink_exclusion_filter = "resource.type=gce_instance AND logName=projects/example/logs/syslog"
    ```
  EOF
  type        = string
  default     = null
}
