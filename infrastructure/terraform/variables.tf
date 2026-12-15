variable "project_name" {
  description = "Stable project identifier used in infrastructure naming."
  type        = string
  default     = "arayeshi"
}

variable "environment" {
  description = "Deployment environment."
  type        = string
  validation {
    condition     = contains(["development", "staging", "production", "dr"], var.environment)
    error_message = "environment must be development, staging, production, or dr"
  }
}

variable "region" {
  description = "Provider region chosen after residency and latency review."
  type        = string
}
