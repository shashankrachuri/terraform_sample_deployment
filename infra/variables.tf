
variable "location" { default = "eastus2" }
variable "rg_name"  { default = "rg-pythonapp-dev" }

variable "app_name" {
  description = "Must be globally unique (used in hostname)."
  type        = string
}

variable "python_version" {
  default = "3.11"
}

