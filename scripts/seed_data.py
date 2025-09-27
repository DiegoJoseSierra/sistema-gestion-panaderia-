"""
Script to seed the database with sample data
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app.models import Base, Producto, CategoriaEnum

def seed_database():
    """Seed the database with sample data"""
    # Create tables
    Base.metadata.create_all(bind=engine)
    
    # Create session
    db = SessionLocal()
    
    try:
        # Check if data already exists
        if db.query(Producto).count() > 0:
            print("Database already has data. Skipping seed.")
            return
        
        # Sample data
        sample_products = [
            {
                "nombre": "Pan Francés",
                "sku": "PAN-0001",
                "categoria": CategoriaEnum.PAN,
                "precio_unitario": 1.25,
                "stock": 120,
                "disponible": True
            },
            {
                "nombre": "Croissant",
                "sku": "PAS-0101",
                "categoria": CategoriaEnum.PASTELERIA,
                "precio_unitario": 2.75,
                "stock": 60,
                "disponible": True
            },
            {
                "nombre": "Café Americano",
                "sku": "BEB-0001",
                "categoria": CategoriaEnum.BEBIDAS,
                "precio_unitario": 3.50,
                "stock": 200,
                "disponible": True
            },
            {
                "nombre": "Torta de Chocolate",
                "sku": "PAS-0002",
                "categoria": CategoriaEnum.PASTELERIA,
                "precio_unitario": 15.99,
                "stock": 5,
                "disponible": True
            },
            {
                "nombre": "Pan Integral",
                "sku": "PAN-0002",
                "categoria": CategoriaEnum.PAN,
                "precio_unitario": 2.00,
                "stock": 80,
                "disponible": True
            }
        ]
        
        # Insert sample data
        for product_data in sample_products:
            producto = Producto(**product_data)
            db.add(producto)
        
        db.commit()
        print(f"Successfully seeded {len(sample_products)} products to the database.")
        
    except Exception as e:
        print(f"Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
