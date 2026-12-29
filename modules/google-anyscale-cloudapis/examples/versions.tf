terraform {
  required_version = ">= 1.9.0"

  required_providers {
    google = {
      source  = "hashicorp/google"
      version = ">= 5.41, < 7.0"
    }
    google-beta = {
      source  = "hashicorp/google-beta"
      version = "~> 4.0"
    }
  }
}

provider "google" {
  project = var.google_project_id
  region  = var.google_region
}
provider "google-beta" {
  project = var.google_project_id
  region  = var.google_region
}
