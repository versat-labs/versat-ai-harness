mock_provider "azurerm" {}
run "contract" {
  command = plan
  assert {
    condition     = !output.service.public_data && output.service.network.dmz != output.service.network.private && output.service.minimum >= 2 && output.service.maximum >= output.service.minimum && length(output.service.pool) >= 2 && output.service.routes[0] == "internet:443->dmz" && output.service.routes[1] == "dmz:8443->private" && output.service.egress[0] == "proxy:443" && output.service.cache[0] == "/static/*" && endswith(output.service.discovery, ".svc.cluster.local")
    error_message = "Unsafe service contract"
  }
  assert {
    condition     = azurerm_subnet.zones["private"].address_prefixes[0] == "10.0.2.0/24" && one(azurerm_network_security_group.edge.security_rule).destination_port_range == "443" && one(azurerm_network_security_group.edge.security_rule).destination_address_prefix == var.dmz
    error_message = "Review subnet and edge settings"
  }
}
