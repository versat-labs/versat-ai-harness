terraform {
  required_version = "= 1.14.5"
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "= 7.15.0"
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
resource "google_compute_network" "service" {
  name                    = "service"
  auto_create_subnetworks = false
}
resource "google_compute_subnetwork" "zones" {
  for_each      = local.zones
  name          = each.key
  network       = google_compute_network.service.id
  ip_cidr_range = each.value
  region        = "us-central1"
}
resource "google_compute_firewall" "edge" {
  name          = "edge"
  network       = google_compute_network.service.name
  source_ranges = ["0.0.0.0/0"]
  target_tags   = ["edge"]
  allow {
    protocol = "tcp"
    ports    = ["443"]
  }
}
output "service" {
  value = {
    network     = local.zones
    identity    = "service account"
    edge        = "Cloud CDN"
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

