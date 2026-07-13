"""
Configuration Management
Handles all environment variables and settings
"""
from pydantic_settings import BaseSettings
from typing import List, Optional
import os
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings from environment variables"""
    
    # ========================================================================
    # FastAPI Configuration
    # ========================================================================
    FASTAPI_ENV: str = os.getenv("FASTAPI_ENV", "development")
    FASTAPI_LOG_LEVEL: str = os.getenv("FASTAPI_LOG_LEVEL", "INFO")
    PORT: int = int(os.getenv("PORT", 8000))
    API_KEY: str = os.getenv("API_KEY", "sk-default-key")
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:8000",
        os.getenv("FRONTEND_URL", "http://localhost:3000")
    ]
    
    # ========================================================================
    # LLM Configuration
    # ========================================================================
    LLM_PROVIDER: str = os.getenv("LLM_PROVIDER", "ollama")  # ollama, azure, openai
    LLM_MODEL: str = os.getenv("LLM_MODEL", "mistral")
    LLM_ENDPOINT: str = os.getenv("LLM_ENDPOINT", "http://localhost:11434")
    LLM_TEMPERATURE: float = float(os.getenv("LLM_TEMPERATURE", "0.2"))
    LLM_MAX_TOKENS: int = int(os.getenv("LLM_MAX_TOKENS", "2048"))
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    AZURE_OPENAI_KEY: Optional[str] = os.getenv("AZURE_OPENAI_KEY")
    AZURE_OPENAI_ENDPOINT: Optional[str] = os.getenv("AZURE_OPENAI_ENDPOINT")
    
    # ========================================================================
    # Vector Database
    # ========================================================================
    VECTORDB_TYPE: str = os.getenv("VECTORDB_TYPE", "milvus")  # milvus, opensearch
    VECTORDB_HOST: str = os.getenv("VECTORDB_HOST", "localhost")
    VECTORDB_PORT: int = int(os.getenv("VECTORDB_PORT", "19530"))
    VECTORDB_DATABASE: str = os.getenv("VECTORDB_DATABASE", "rca_agent")
    VECTORDB_TIMEOUT: int = int(os.getenv("VECTORDB_TIMEOUT", "60"))
    
    # ========================================================================
    # Kafka Configuration
    # ========================================================================
    KAFKA_BOOTSTRAP_SERVERS: str = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
    KAFKA_CONSUMER_GROUP: str = os.getenv("KAFKA_CONSUMER_GROUP", "rca-agent")
    KAFKA_TOPIC: str = os.getenv("KAFKA_TOPIC", "kubernetes-events")
    KAFKA_TIMEOUT: int = int(os.getenv("KAFKA_TIMEOUT", "10"))
    
    # ========================================================================
    # Prometheus Configuration
    # ========================================================================
    PROMETHEUS_URL: str = os.getenv("PROMETHEUS_URL", "http://localhost:9090")
    PROMETHEUS_TIMEOUT: int = int(os.getenv("PROMETHEUS_TIMEOUT", "30"))
    PROMETHEUS_STEP: str = os.getenv("PROMETHEUS_STEP", "15s")
    
    # ========================================================================
    # Loki Configuration
    # ========================================================================
    LOKI_URL: str = os.getenv("LOKI_URL", "http://localhost:3100")
    LOKI_TIMEOUT: int = int(os.getenv("LOKI_TIMEOUT", "30"))
    LOKI_BATCH_SIZE: int = int(os.getenv("LOKI_BATCH_SIZE", "100"))
    
    # ========================================================================
    # Kubernetes Configuration
    # ========================================================================
    KUBECONFIG: str = os.getenv("KUBECONFIG", "~/.kube/config")
    K8S_NAMESPACE: str = os.getenv("K8S_NAMESPACE", "default")
    K8S_TIMEOUT: int = int(os.getenv("K8S_TIMEOUT", "30"))
    OPENSHIFT_API_URL: Optional[str] = os.getenv("OPENSHIFT_API_URL")
    OPENSHIFT_TOKEN: Optional[str] = os.getenv("OPENSHIFT_TOKEN")
    IS_OPENSHIFT: bool = os.getenv("IS_OPENSHIFT", "false").lower() == "true"
    
    # ========================================================================
    # Database Configuration
    # ========================================================================
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql://rca_user:rca_password@localhost:5432/rca_agent"
    )
    DATABASE_POOL_SIZE: int = int(os.getenv("DATABASE_POOL_SIZE", "20"))
    DATABASE_MAX_OVERFLOW: int = int(os.getenv("DATABASE_MAX_OVERFLOW", "10"))
    DATABASE_POOL_RECYCLE: int = int(os.getenv("DATABASE_POOL_RECYCLE", "3600"))
    
    # ========================================================================
    # Redis Configuration
    # ========================================================================
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379")
    REDIS_DB: int = int(os.getenv("REDIS_DB", "0"))
    REDIS_TIMEOUT: int = int(os.getenv("REDIS_TIMEOUT", "5"))
    
    # ========================================================================
    # Logging Configuration
    # ========================================================================
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FORMAT: str = os.getenv("LOG_FORMAT", "json")  # json or text
    
    # ========================================================================
    # Security Configuration
    # ========================================================================
    SECRET_KEY: str = os.getenv("SECRET_KEY", "change-me-in-production")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
    
    class Config:
        case_sensitive = True
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance"""
    return Settings()
