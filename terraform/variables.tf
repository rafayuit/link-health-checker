variable "aws_region" {
  description = "AWS region to deploy into"
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Name used to prefix all resources"
  type        = string
  default     = "link-checker"
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "production"
}
