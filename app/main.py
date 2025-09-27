"""
FastAPI main application
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import router
from app.database import engine
from app.models import Base

# Database tables will be created by Alembic migrations
# Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(
    title="Sistema de Gestión de Productos de Panadería",
    description="API REST para gestionar el catálogo de productos de una panadería",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(router)

@app.get("/")
def read_root():
    """Root endpoint with API information"""
    return {
        "message": "Sistema de Gestión de Productos de Panadería",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}
