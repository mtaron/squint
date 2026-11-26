provider "aws" {
  # Keep in sync with s3.region in infrastructure/environments/development.yaml
  region = "us-west-2"
  # The profile in .aws/config points every AWS service at Floci in the dev cluster
  profile = "squint-dev"

  # Floci: the profile supplies endpoint_url; the SDK ignores its s3.addressing_style
  s3_use_path_style           = true
  skip_credentials_validation = true
  skip_requesting_account_id  = true
  skip_metadata_api_check     = true

  default_tags {
    tags = {
      project     = "squint"
      environment = "development"
      managed-by  = "opentofu"
    }
  }
}
