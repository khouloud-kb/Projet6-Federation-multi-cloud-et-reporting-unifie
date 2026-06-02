output "infrastructure_endpoints" {
  value = {
    postgresql = "localhost:5432"
    redis      = "localhost:6379"
    trino      = "localhost:8080"
  }
  description = "Infrastructure endpoints"
}

output "connection_strings" {
  value = {
    postgresql = "postgresql://trino_user:Trino-123@localhost:5432/federated_data"
    redis      = "redis://localhost:6379"
    trino      = "http://localhost:8080"
  }
  description = "Connection strings for all services"
}

output "deployment_message" {
  value = "✅ Infrastructure déployée avec Terraform! PostgreSQL:5432 | Redis:6379 | Trino:8080"
}