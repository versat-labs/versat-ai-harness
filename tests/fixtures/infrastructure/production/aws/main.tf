terraform {
  required_version = "= 1.14.5"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "= 6.28.0"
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
resource "aws_vpc" "service" {
  cidr_block           = "10.0.0.0/16"
  enable_dns_hostnames = true
}
resource "aws_subnet" "zones" {
  for_each                = local.zones
  vpc_id                  = aws_vpc.service.id
  cidr_block              = each.value
  map_public_ip_on_launch = false
}
resource "aws_security_group" "edge" {
  name   = "edge"
  vpc_id = aws_vpc.service.id
  ingress {
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  egress {
    from_port   = 8443
    to_port     = 8443
    protocol    = "tcp"
    cidr_blocks = [local.zones.private]
  }
}
output "service" {
  value = {
    network     = local.zones
    identity    = "IAM role"
    edge        = "CloudFront"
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

