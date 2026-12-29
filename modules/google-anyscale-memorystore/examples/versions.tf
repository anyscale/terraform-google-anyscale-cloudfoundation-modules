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
  project = var.google_project_id
  region  = var.google_region
}
