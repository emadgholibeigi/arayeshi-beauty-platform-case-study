locals {
  name_prefix = "${var.project_name}-${var.environment}"
  common_tags = {
    project     = var.project_name
    environment = var.environment
    managed_by  = "terraform"
  }
}

# Cloud resources are intentionally added after the provider, account, region,
# residency requirements, and budget are approved in a deployment ADR.
