terraform {
  required_version = "= 1.14.5"
  required_providers {
    supabase = {
      source  = "supabase/supabase"
      version = "= 1.12.0"
    }
  }
}
variable "synthetic_password" {
  type      = string
  sensitive = true
}
resource "supabase_project" "example" {
  organization_id   = "fixture"
  name              = "service"
  region            = "us-east-1"
  database_password = var.synthetic_password
}
output "project_name" {
  value = supabase_project.example.name
}
