output "api_endpoint" {
  value       = aws_apigatewayv2_api.kettenki_api.api_endpoint
  description = "KettenKI API Gateway endpoint"
}