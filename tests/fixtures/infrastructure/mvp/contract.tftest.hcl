run "contract" {
  command = plan
  assert {
    condition     = terraform_data.content.input.target == "development" && startswith(terraform_data.content.input.cms, "https://") && startswith(terraform_data.content.input.list, "https://")
    error_message = "Unsafe service contract"
  }
}
