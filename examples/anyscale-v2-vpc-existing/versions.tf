terraform {
  required_version = ">= 1.9.0"

  required_providers {
    google = {
      source  = "hashicorp/google"
      version = ">= 5.41, < 7.0"
    }
  }
}

provider "google" {
  region = var.anyscale_google_region
  zone   = var.anyscale_google_zone
}
