terraform {
  required_version = ">= 1.0"
  
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {
  host = "npipe:////./pipe/docker_engine"
}

# Réseau Docker
resource "docker_network" "multicloud" {
  name   = "multicloud-network"
  driver = "bridge"
}

# PostgreSQL
resource "docker_image" "postgres" {
  name         = "postgres:15-alpine"
  keep_locally = true
}

resource "docker_container" "postgres" {
  name  = "postgres-local"
  image = docker_image.postgres.image_id
  
  ports {
    internal = 5432
    external = 5432
  }
  
  env = [
    "POSTGRES_USER=trino_user",
    "POSTGRES_PASSWORD=Trino-123",
    "POSTGRES_DB=federated_data"
  ]
  
  volumes {
    host_path      = "C:/projet-multicloud/postgres_data"
    container_path = "/var/lib/postgresql/data"
  }
  
  networks_advanced {
    name = docker_network.multicloud.name
  }
}

# Redis
resource "docker_image" "redis" {
  name         = "redis:7-alpine"
  keep_locally = true
}

resource "docker_container" "redis" {
  name  = "redis-cache"
  image = docker_image.redis.image_id
  
  ports {
    internal = 6379
    external = 6379
  }
  
  command = [
    "redis-server",
    "--maxmemory", "512mb",
    "--maxmemory-policy", "allkeys-lru"
  ]
  
  volumes {
    host_path      = "C:/projet-multicloud/redis_data"
    container_path = "/data"
  }
  
  networks_advanced {
    name = docker_network.multicloud.name
  }
}

# Trino
resource "docker_image" "trino" {
  name         = "trinodb/trino:428"
  keep_locally = true
}

resource "docker_container" "trino" {
  name  = "trino-coordinator"
  image = docker_image.trino.image_id
  
  ports {
    internal = 8080
    external = 8080
  }
  
  env = [
    "TRINO_ADMIN_USER=admin",
    "TRINO_ADMIN_PASSWORD=admin123"
  ]
  
  volumes {
    host_path      = "C:/projet-multicloud/trino-config"
    container_path = "/etc/trino"
  }
  
  networks_advanced {
    name = docker_network.multicloud.name
  }
  
  depends_on = [docker_container.postgres]
}