mock_provider "aws" {}
run "contract" {
  command = plan
  assert {
    condition     = !output.service.public_data && output.service.network.dmz != output.service.network.private && output.service.minimum >= 2 && output.service.maximum >= output.service.minimum && length(output.service.pool) >= 2 && output.service.routes[0] == "internet:443->dmz" && output.service.routes[1] == "dmz:8443->private" && output.service.egress[0] == "proxy:443" && output.service.cache[0] == "/static/*" && endswith(output.service.discovery, ".svc.cluster.local")
    error_message = "Unsafe service contract"
  }
  assert {
    condition     = !aws_subnet.zones["private"].map_public_ip_on_launch && aws_subnet.zones["private"].cidr_block == "10.0.2.0/24" && one(aws_security_group.edge.ingress).from_port == 443 && one(aws_security_group.edge.egress).to_port == 8443
    error_message = "Review subnet and edge settings"
  }
}
