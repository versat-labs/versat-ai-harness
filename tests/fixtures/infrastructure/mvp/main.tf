terraform {
  required_version = "= 1.14.5"
}

resource "terraform_data" "content" {
  input = {
    cms        = "https://cms.example.invalid"
    list       = "https://list.example.invalid"
    secret_ref = "vault://content"
    target     = "development"
  }
}

