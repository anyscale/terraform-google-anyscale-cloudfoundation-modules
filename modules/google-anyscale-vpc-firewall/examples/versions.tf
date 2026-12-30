terraform {
  required_version = ">= 1.9.0"

  required_providers {
    google = {
      source  = "hashicorp/google"
      version = ">= 5.43, < 7.0"
    }
  }
}

provider "google" {
  region  = var.google_region
  project = var.google_project_id
}
