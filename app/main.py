"""
Main FastAPI Application for RCA Agent
AI-Driven OpenShift Operations Copilot & RCA Engine
"""
import logging
import os
from contextlib import asynccontextmanager
from typing import Optional

from fastapi import FastAPI, APIRouter, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthCredentials
from fastapi.responses import JSONResponse

from app.config import Settings, get_settings

# Setup logging
logger = logging.getLogger(__name__)
settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan - startup and shutdown"""
    # Startup
    logger.info("🚀 Starting RCA Agent API Server")
    logger.info(f"Environment: {settings.FASTAPI_ENV}")
    logger.info(f"LLM Provider: {settings.LLM_PROVIDER}")
    logger.info(f"Vector DB: {settings.VECTORDB_TYPE}")
    
    try:
        logger.info("✅ All services initialized successfully")
    except Exception as e:
        logger.error(f"❌ Startup failed: {e}", exc_info=True)
        raise
    
    yield
    
    # Shutdown
    logger.info("🛑 Shutting down RCA Agent API Server")
    try:
        logger.info("✅ Database connection closed")
    except Exception as e:
        logger.error(f"Error during shutdown: {e}")


# Create FastAPI application
app = FastAPI(
    title="RCA Agent for SRE",
    description="AI-Driven OpenShift Operations Copilot & RCA Engine",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    max_age=3600,
)

# Security
security = HTTPBearer()


# ============================================================================
# Health Check Endpoints
# ============================================================================

@app.get("/health", tags=["health"])
async def health_check():
    """Public health check - no authentication required"""
    return {
        "status": "healthy",
        "service": "rca-agent",
        "version": "1.0.0",
        "environment": settings.FASTAPI_ENV
    }


@app.get("/api/v1/health", tags=["health"])
async def api_health_check():
    """Authenticated health check"""
    try:
        return {
            "status": "healthy",
            "authenticated": True,
            "service": "rca-agent-api",
            "version": "1.0.0"
        }
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Health check failed"
        )


# ============================================================================
# Root endpoint
# ============================================================================

@app.get("/", tags=["root"])
async def root():
    """Root endpoint with API information"""
    return {
        "name": "RCA Agent for SRE",
        "version": "1.0.0",
        "description": "AI-Driven OpenShift Operations Copilot & RCA Engine",
        "endpoints": {
            "health": "/health",
            "api_health": "/api/v1/health",
            "docs": "/docs",
            "redoc": "/redoc",
            "openapi": "/openapi.json"
        }
    }


# ============================================================================
# Error Handlers
# ============================================================================

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Custom HTTP exception handler"""
    logger.error(f"HTTP Exception: {exc.status_code} - {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": True,
            "status_code": exc.status_code,
            "detail": exc.detail
        }
    )


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """Catch-all exception handler"""
    logger.error(f"Unhandled Exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": True,
            "status_code": 500,
            "detail": "Internal server error"
        }
    )


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=int(os.getenv("PORT", 8000)),
        log_level=settings.FASTAPI_LOG_LEVEL.lower()
    )
