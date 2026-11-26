terraform {
  required_version = ">= 1.10"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.72"
    }
  }

  # Dev state is local: Floci resources are disposable, and a state bucket inside Floci adds no safety.
  # Real AWS environments will use the s3 backend with use_lockfile.
  backend "local" {}
}
