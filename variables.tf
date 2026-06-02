variable "postgres_user" {
  type    = string
  default = "trino_user"
}

variable "postgres_password" {
  type      = string
  sensitive = true
  default   = "Trino-123"
}

variable "postgres_db" {
  type    = string
  default = "federated_data"
}

variable "postgres_port" {
  type    = number
  default = 5432
}

variable "redis_port" {
  type    = number
  default = 6379
}

variable "trino_port" {
  type    = number
  default = 8080
}

variable "environment" {
  type    = string
  default = "development"
}