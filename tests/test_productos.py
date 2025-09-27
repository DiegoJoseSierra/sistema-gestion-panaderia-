"""
Unit tests for product endpoints
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from app.models import Producto
from app.schemas import CategoriaEnum

class TestProductoEndpoints:
    """Test class for product endpoints"""
    
    def test_crear_producto_success(self, client: TestClient, sample_product_data):
        """Test successful product creation"""
        response = client.post("/api/v1/productos/", json=sample_product_data)
        
        assert response.status_code == 201
        data = response.json()
        assert data["nombre"] == sample_product_data["nombre"]
        assert data["sku"] == sample_product_data["sku"]
        assert data["categoria"] == sample_product_data["categoria"]
        assert data["precio_unitario"] == sample_product_data["precio_unitario"]
        assert data["stock"] == sample_product_data["stock"]
        assert data["disponible"] == sample_product_data["disponible"]
        assert "id" in data
        assert "fecha_registro" in data
        assert "fecha_actualizacion" in data
    
    def test_crear_producto_validation_errors(self, client: TestClient):
        """Test product creation validation errors"""
        # Test empty name
        invalid_data = {
            "nombre": "",
            "sku": "PAN-0001",
            "categoria": "Pan",
            "precio_unitario": 1.25,
            "stock": 120
        }
        response = client.post("/api/v1/productos/", json=invalid_data)
        assert response.status_code == 422
        
        # Test negative price
        invalid_data = {
            "nombre": "Pan Francés",
            "sku": "PAN-0001",
            "categoria": "Pan",
            "precio_unitario": -1.25,
            "stock": 120
        }
        response = client.post("/api/v1/productos/", json=invalid_data)
        assert response.status_code == 422
        
        # Test negative stock
        invalid_data = {
            "nombre": "Pan Francés",
            "sku": "PAN-0001",
            "categoria": "Pan",
            "precio_unitario": 1.25,
            "stock": -1
        }
        response = client.post("/api/v1/productos/", json=invalid_data)
        assert response.status_code == 422
        
        # Test invalid category
        invalid_data = {
            "nombre": "Pan Francés",
            "sku": "PAN-0001",
            "categoria": "InvalidCategory",
            "precio_unitario": 1.25,
            "stock": 120
        }
        response = client.post("/api/v1/productos/", json=invalid_data)
        assert response.status_code == 422
        
        # Test price with more than 2 decimal places
        invalid_data = {
            "nombre": "Pan Francés",
            "sku": "PAN-0001",
            "categoria": "Pan",
            "precio_unitario": 1.256,
            "stock": 120
        }
        response = client.post("/api/v1/productos/", json=invalid_data)
        assert response.status_code == 422
    
    def test_crear_producto_sku_duplicate(self, client: TestClient, sample_product_data):
        """Test product creation with duplicate SKU"""
        # Create first product
        response = client.post("/api/v1/productos/", json=sample_product_data)
        assert response.status_code == 201
        
        # Try to create second product with same SKU
        response = client.post("/api/v1/productos/", json=sample_product_data)
        assert response.status_code == 400
        assert "SKU ya existe" in response.json()["detail"]
    
    def test_listar_productos_empty(self, client: TestClient):
        """Test listing products when database is empty"""
        response = client.get("/api/v1/productos/")
        
        assert response.status_code == 200
        data = response.json()
        assert data["items"] == []
        assert data["total"] == 0
        assert data["page"] == 1
        assert data["size"] == 10
    
    def test_listar_productos_with_data(self, client: TestClient, sample_product_data, sample_product_data_2):
        """Test listing products with data"""
        # Create two products
        client.post("/api/v1/productos/", json=sample_product_data)
        client.post("/api/v1/productos/", json=sample_product_data_2)
        
        # List products
        response = client.get("/api/v1/productos/")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data["items"]) == 2
        assert data["total"] == 2
        assert data["page"] == 1
        assert data["size"] == 10
    
    def test_listar_productos_pagination(self, client: TestClient, sample_product_data):
        """Test product listing pagination"""
        # Create 5 products
        for i in range(5):
            product_data = sample_product_data.copy()
            product_data["sku"] = f"PAN-{i:04d}"
            client.post("/api/v1/productos/", json=product_data)
        
        # Test first page
        response = client.get("/api/v1/productos/?page=1&size=2")
        assert response.status_code == 200
        data = response.json()
        assert len(data["items"]) == 2
        assert data["page"] == 1
        assert data["size"] == 2
        assert data["total"] == 5
        
        # Test second page
        response = client.get("/api/v1/productos/?page=2&size=2")
        assert response.status_code == 200
        data = response.json()
        assert len(data["items"]) == 2
        assert data["page"] == 2
        assert data["size"] == 2
        assert data["total"] == 5
    
    def test_obtener_producto_success(self, client: TestClient, sample_product_data):
        """Test successful product retrieval by ID"""
        # Create product
        response = client.post("/api/v1/productos/", json=sample_product_data)
        product_id = response.json()["id"]
        
        # Get product
        response = client.get(f"/api/v1/productos/{product_id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == product_id
        assert data["nombre"] == sample_product_data["nombre"]
        assert data["sku"] == sample_product_data["sku"]
    
    def test_obtener_producto_not_found(self, client: TestClient):
        """Test product retrieval with non-existent ID"""
        response = client.get("/api/v1/productos/999")
        
        assert response.status_code == 404
        assert "Producto no encontrado" in response.json()["detail"]
    
    def test_actualizar_producto_success(self, client: TestClient, sample_product_data):
        """Test successful product update"""
        # Create product
        response = client.post("/api/v1/productos/", json=sample_product_data)
        product_id = response.json()["id"]
        
        # Update product
        update_data = {
            "nombre": "Pan Francés Actualizado",
            "precio_unitario": 1.50,
            "stock": 150
        }
        response = client.put(f"/api/v1/productos/{product_id}", json=update_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["nombre"] == update_data["nombre"]
        assert data["precio_unitario"] == update_data["precio_unitario"]
        assert data["stock"] == update_data["stock"]
        # SKU should remain unchanged
        assert data["sku"] == sample_product_data["sku"]
    
    def test_actualizar_producto_sku_duplicate(self, client: TestClient, sample_product_data, sample_product_data_2):
        """Test product update with duplicate SKU"""
        # Create two products
        response1 = client.post("/api/v1/productos/", json=sample_product_data)
        response2 = client.post("/api/v1/productos/", json=sample_product_data_2)
        product1_id = response1.json()["id"]
        product2_sku = response2.json()["sku"]
        
        # Try to update first product with second product's SKU
        update_data = {"sku": product2_sku}
        response = client.put(f"/api/v1/productos/{product1_id}", json=update_data)
        
        assert response.status_code == 400
        assert "SKU ya existe" in response.json()["detail"]
    
    def test_actualizar_producto_not_found(self, client: TestClient):
        """Test product update with non-existent ID"""
        update_data = {"nombre": "Producto Actualizado"}
        response = client.put("/api/v1/productos/999", json=update_data)
        
        assert response.status_code == 404
        assert "Producto no encontrado" in response.json()["detail"]
    
    def test_eliminar_producto_success(self, client: TestClient, sample_product_data):
        """Test successful product deletion"""
        # Create product
        response = client.post("/api/v1/productos/", json=sample_product_data)
        product_id = response.json()["id"]
        
        # Delete product
        response = client.delete(f"/api/v1/productos/{product_id}")
        
        assert response.status_code == 204
        
        # Verify product is deleted
        response = client.get(f"/api/v1/productos/{product_id}")
        assert response.status_code == 404
    
    def test_eliminar_producto_not_found(self, client: TestClient):
        """Test product deletion with non-existent ID"""
        response = client.delete("/api/v1/productos/999")
        
        assert response.status_code == 404
        assert "Producto no encontrado" in response.json()["detail"]
    
    def test_root_endpoint(self, client: TestClient):
        """Test root endpoint"""
        response = client.get("/")
        
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data
        assert "docs" in data
    
    def test_health_check(self, client: TestClient):
        """Test health check endpoint"""
        response = client.get("/health")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"

class TestProductoValidation:
    """Test class for product validation"""
    
    def test_sku_validation(self, client: TestClient):
        """Test SKU validation"""
        # Test empty SKU
        invalid_data = {
            "nombre": "Pan Francés",
            "sku": "",
            "categoria": "Pan",
            "precio_unitario": 1.25,
            "stock": 120
        }
        response = client.post("/api/v1/productos/", json=invalid_data)
        assert response.status_code == 422
        
        # Test SKU with only spaces
        invalid_data["sku"] = "   "
        response = client.post("/api/v1/productos/", json=invalid_data)
        assert response.status_code == 422
    
    def test_precio_validation(self, client: TestClient):
        """Test price validation"""
        # Test zero price
        invalid_data = {
            "nombre": "Pan Francés",
            "sku": "PAN-0001",
            "categoria": "Pan",
            "precio_unitario": 0,
            "stock": 120
        }
        response = client.post("/api/v1/productos/", json=invalid_data)
        assert response.status_code == 422
    
    def test_categoria_validation(self, client: TestClient):
        """Test category validation"""
        valid_categories = ["Pan", "Pastelería", "Bebidas", "Otros"]
        
        for categoria in valid_categories:
            valid_data = {
                "nombre": f"Producto {categoria}",
                "sku": f"TEST-{categoria[:3].upper()}",
                "categoria": categoria,
                "precio_unitario": 1.25,
                "stock": 120
            }
            response = client.post("/api/v1/productos/", json=valid_data)
            assert response.status_code == 201
