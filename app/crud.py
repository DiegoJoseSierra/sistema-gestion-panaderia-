"""
CRUD operations for products
"""
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import List, Optional
from app.models import Producto
from app.schemas import ProductoCreate, ProductoUpdate

class ProductoCRUD:
    """CRUD operations for Producto model"""
    
    def create(self, db: Session, producto: ProductoCreate) -> Producto:
        """Create a new product"""
        db_producto = Producto(**producto.dict())
        try:
            db.add(db_producto)
            db.commit()
            db.refresh(db_producto)
            return db_producto
        except IntegrityError as e:
            db.rollback()
            if "sku" in str(e):
                raise ValueError("El SKU ya existe")
            raise e
    
    def get_by_id(self, db: Session, producto_id: int) -> Optional[Producto]:
        """Get product by ID"""
        return db.query(Producto).filter(Producto.id == producto_id).first()
    
    def get_by_sku(self, db: Session, sku: str) -> Optional[Producto]:
        """Get product by SKU"""
        return db.query(Producto).filter(Producto.sku == sku).first()
    
    def get_all(self, db: Session, skip: int = 0, limit: int = 100) -> List[Producto]:
        """Get all products with pagination"""
        return db.query(Producto).offset(skip).limit(limit).all()
    
    def get_all_count(self, db: Session) -> int:
        """Get total count of products"""
        return db.query(Producto).count()
    
    def update(self, db: Session, producto_id: int, producto_update: ProductoUpdate) -> Optional[Producto]:
        """Update a product"""
        db_producto = self.get_by_id(db, producto_id)
        if not db_producto:
            return None
        
        # Check if SKU is being updated and if it already exists
        if producto_update.sku and producto_update.sku != db_producto.sku:
            existing_producto = self.get_by_sku(db, producto_update.sku)
            if existing_producto:
                raise ValueError("El SKU ya existe")
        
        # Update only provided fields
        update_data = producto_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_producto, field, value)
        
        try:
            db.commit()
            db.refresh(db_producto)
            return db_producto
        except IntegrityError as e:
            db.rollback()
            if "sku" in str(e):
                raise ValueError("El SKU ya existe")
            raise e
    
    def delete(self, db: Session, producto_id: int) -> bool:
        """Delete a product"""
        db_producto = self.get_by_id(db, producto_id)
        if not db_producto:
            return False
        
        db.delete(db_producto)
        db.commit()
        return True

# Create instance
producto_crud = ProductoCRUD()
