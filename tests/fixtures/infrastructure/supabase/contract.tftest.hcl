mock_provider "supabase" {}
run "contract" {
  command = plan
  variables {
    synthetic_password = "SyntheticOnly-128!"
  }
  assert {
    condition     = output.project_name == "service"
    error_message = "Unsafe service contract"
  }
}
