# terraform/s3.tf
resource "aws_s3_bucket" "kettenki_bucket" {
  bucket = var.s3_bucket_name
  acl    = "private"
}
