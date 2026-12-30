terraform {
  required_version = ">= 1.9.0"

  required_providers {
    # A minimum only, so this example follows the latest release. The provider can still
    # make breaking changes, so pin a version in your own configuration.
    anyscale = {
      source  = "anyscale/anyscale"
      version = ">= 0.52.0"
    }
    google = {
      source  = "hashicorp/google"
      version = ">= 5.43, < 7.0"
    }
  }
}

provider "google" {
  region = var.anyscale_google_region
  zone   = var.anyscale_google_zone
}

# Reads the API token from ANYSCALE_CLI_TOKEN, or from the file that
# `anyscale login` writes. Don't put a token in this file.
provider "anyscale" {}
