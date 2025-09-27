"""
SQLAlchemy models for the bakery product management system
"""
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Enum
from sqlalchemy.sql import func
from sqlalchemy.dialects.postgresql import ENUM
from app.database import Base
import enum

class CategoriaEnum(str, enum.Enum):
    """Enum for product categories"""
    PAN = "Pan"
    PASTELERIA = "Pastelería"
    BEBIDAS = "Bebidas"
    OTROS = "Otros"

class Producto(Base):
    """
    Product model for bakery items
    """
    __tablename__ = "productos"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre = Column(String(150), nullable=False, index=True)
    sku = Column(String(20), unique=True, nullable=False, index=True)
    categoria = Column(ENUM(CategoriaEnum), nullable=False)
    precio_unitario = Column(Float, nullable=False)
    stock = Column(Integer, nullable=False, default=0)
    disponible = Column(Boolean, default=True, nullable=False)
    fecha_registro = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    fecha_actualizacion = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    
    def __repr__(self):
        return f"<Producto(id={self.id}, nombre='{self.nombre}', sku='{self.sku}')>"
