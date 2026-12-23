terraform {
  required_version = ">= 1.5.0"
}

variable "project_name" {
  type        = string
  default     = "community-project"
  description = "Demo project identifier"
  validation {
    condition     = can(regex("^[a-z][a-z0-9-]*$", var.project_name))
    error_message = "Use lowercase letters, digits, and dashes, starting with a letter."
  }
}

locals {
  tags = {
    project     = var.project_name
    environment = "demo"
    managed_by  = "terraform"
  }
}

output "resource_tags" {
  value = local.tags
}
