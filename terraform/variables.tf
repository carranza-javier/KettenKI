# terraform/variables.tf
variable "region" {
  description = "AWS region"
  type        = string
  default     = "eu-central-1"
}

variable "lambda_function_name" {
  description = "Name of the Lambda function"
  type        = string
  default     = "KettenKIProcessEvent"
}

variable "s3_bucket_name" {
  description = "S3 bucket for logs or outputs"
  type        = string
  default     = "kettenki-outputs"
}

variable "bedrock_model" {
  description = "Bedrock model name"
  type        = string
  default     = "claude-3-haiku"
}

variable "lambda_runtime" {
  description = "Lambda runtime"
  type        = string
  default     = "python3.10"
}
