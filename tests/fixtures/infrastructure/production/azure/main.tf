terraform {
  required_version = "= 1.14.5"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "= 4.57.0"
    }
  }
}

variable "dmz" {
  type    = string
  default = "10.0.1.0/24"
  validation {
    condition     = can(regex("^10[.]0[.]([0-9]|[1-9][0-9])[.]0/24$", var.dmz)) && var.dmz != "10.0.2.0/24"
    error_message = "Select a separate /24 inside the reviewed range."
  }
}
locals {
  zones = { dmz = var.dmz, private = "10.0.2.0/24" }
}
resource "azurerm_virtual_network" "service" {
  name                = "service"
  address_space       = ["10.0.0.0/16"]
  location            = "eastus"
  resource_group_name = "example"
}
resource "azurerm_subnet" "zones" {
  for_each             = local.zones
  name                 = each.key
  resource_group_name  = "example"
  virtual_network_name = azurerm_virtual_network.service.name
  address_prefixes     = [each.value]
}
resource "azurerm_network_security_group" "edge" {
  name                = "edge"
  resource_group_name = "example"
  location            = "eastus"
  security_rule {
    name                       = "https"
    priority                   = 100
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "443"
    source_address_prefix      = "Internet"
    destination_address_prefix = local.zones.dmz
  }
}
output "service" {
  value = {
    network     = local.zones
    identity    = "managed identity"
    edge        = "Front Door"
    endpoint    = "https://edge.example.invalid"
    monitor     = "alerts/service"
    discovery   = "rehearsal.default.svc.cluster.local"
    routes      = ["internet:443->dmz", "dmz:8443->private"]
    public_data = false
    egress      = ["proxy:443"]
    pool        = ["one", "two"]
    minimum     = 2
    maximum     = 5
    cache       = ["/static/*"]
  }
}

