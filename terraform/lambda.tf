# terraform/lambda.tf
resource "aws_lambda_function" "process_event" {
  function_name = var.lambda_function_name
  runtime       = var.lambda_runtime
  handler       = "process_event.lambda_handler"
  role          = aws_iam_role.lambda_exec_role.arn
  filename = "../lambda_package.zip"  # Package beforehand including the prompts
  source_code_hash = filebase64sha256("../lambda_package.zip")  # To detect changes

  environment {
    variables = {
      BEDROCK_MODEL = var.bedrock_model
      REGION        = var.region
    }
  }

  timeout = 30
  memory_size = 1024
}
