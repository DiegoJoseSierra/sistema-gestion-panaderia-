"""
Pydantic schemas for request/response validation
"""
from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime
from app.models import CategoriaEnum

class ProductoBase(BaseModel):
    """Base schema for product data"""
    nombre: str = Field(..., min_length=1, max_length=150, description="Nombre del producto")
    sku: str = Field(..., min_length=1, max_length=20, description="SKU único del producto")
    categoria: CategoriaEnum = Field(..., description="Categoría del producto")
    precio_unitario: float = Field(..., gt=0, description="Precio unitario mayor a 0")
    stock: int = Field(..., ge=0, description="Stock disponible (>=0)")
    disponible: bool = Field(True, description="Si el producto está disponible")
    
    @field_validator('precio_unitario')
    @classmethod
    def validate_precio_unitario(cls, v):
        """Validate price has max 2 decimal places"""
        if round(v, 2) != v:
            raise ValueError('El precio debe tener máximo 2 decimales')
        return v
    
    @field_validator('sku')
    @classmethod
    def validate_sku_format(cls, v):
        """Validate SKU format"""
        if not v or len(v.strip()) == 0:
            raise ValueError('El SKU no puede estar vacío')
        return v.strip().upper()

class ProductoCreate(ProductoBase):
    """Schema for creating a new product"""
    pass

class ProductoUpdate(BaseModel):
    """Schema for updating a product"""
    nombre: Optional[str] = Field(None, max_length=150)
    sku: Optional[str] = Field(None, max_length=20)
    categoria: Optional[CategoriaEnum] = None
    precio_unitario: Optional[float] = Field(None, gt=0)
    stock: Optional[int] = Field(None, ge=0)
    disponible: Optional[bool] = None
    
    @field_validator('precio_unitario')
    @classmethod
    def validate_precio_unitario(cls, v):
        """Validate price has max 2 decimal places"""
        if v is not None and round(v, 2) != v:
            raise ValueError('El precio debe tener máximo 2 decimales')
        return v
    
    @field_validator('sku')
    @classmethod
    def validate_sku_format(cls, v):
        """Validate SKU format"""
        if v is not None and (not v or len(v.strip()) == 0):
            raise ValueError('El SKU no puede estar vacío')
        return v.strip().upper() if v else v

class ProductoResponse(ProductoBase):
    """Schema for product response"""
    id: int
    fecha_registro: datetime
    fecha_actualizacion: datetime
    
    class Config:
        from_attributes = True

class ProductoListResponse(BaseModel):
    """Schema for product list response"""
    items: list[ProductoResponse]
    total: int
    page: int
    size: int
    
    class Config:
        from_attributes = True
