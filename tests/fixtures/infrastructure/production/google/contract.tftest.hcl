mock_provider "google" {}
run "contract" {
  command = plan
  assert {
    condition     = !output.service.public_data && output.service.network.dmz != output.service.network.private && output.service.minimum >= 2 && output.service.maximum >= output.service.minimum && length(output.service.pool) >= 2 && output.service.routes[0] == "internet:443->dmz" && output.service.routes[1] == "dmz:8443->private" && output.service.egress[0] == "proxy:443" && output.service.cache[0] == "/static/*" && endswith(output.service.discovery, ".svc.cluster.local")
    error_message = "Unsafe service contract"
  }
  assert {
    condition     = !google_compute_network.service.auto_create_subnetworks && google_compute_subnetwork.zones["private"].ip_cidr_range == "10.0.2.0/24" && contains(google_compute_firewall.edge.target_tags, "edge") && contains(one(google_compute_firewall.edge.allow).ports, "443")
    error_message = "Review subnet and edge settings"
  }
}
