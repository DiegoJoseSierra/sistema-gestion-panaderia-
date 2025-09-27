"""
FastAPI routes for product management
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas import ProductoCreate, ProductoUpdate, ProductoResponse, ProductoListResponse
from app.crud import producto_crud

router = APIRouter()

@router.post("/api/v1/productos/", response_model=ProductoResponse, status_code=201)
def crear_producto(producto: ProductoCreate, db: Session = Depends(get_db)):
    """
    Crear un nuevo producto
    
    - **nombre**: Nombre del producto (máximo 150 caracteres)
    - **sku**: SKU único del producto (máximo 20 caracteres)
    - **categoria**: Categoría del producto (Pan, Pastelería, Bebidas, Otros)
    - **precio_unitario**: Precio unitario (debe ser mayor a 0, máximo 2 decimales)
    - **stock**: Cantidad en stock (debe ser >= 0)
    - **disponible**: Si el producto está disponible (por defecto True)
    """
    try:
        return producto_crud.create(db, producto)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/api/v1/productos/", response_model=ProductoListResponse)
def listar_productos(
    page: int = Query(1, ge=1, description="Número de página"),
    size: int = Query(10, ge=1, le=100, description="Tamaño de página"),
    db: Session = Depends(get_db)
):
    """
    Listar todos los productos con paginación
    
    - **page**: Número de página (empezando en 1)
    - **size**: Tamaño de página (1-100)
    """
    skip = (page - 1) * size
    productos = producto_crud.get_all(db, skip=skip, limit=size)
    total = producto_crud.get_all_count(db)
    
    return ProductoListResponse(
        items=productos,
        total=total,
        page=page,
        size=size
    )

@router.get("/api/v1/productos/{producto_id}", response_model=ProductoResponse)
def obtener_producto(producto_id: int, db: Session = Depends(get_db)):
    """
    Obtener un producto por su ID
    
    - **producto_id**: ID del producto a consultar
    """
    producto = producto_crud.get_by_id(db, producto_id)
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return producto

@router.put("/api/v1/productos/{producto_id}", response_model=ProductoResponse)
def actualizar_producto(
    producto_id: int, 
    producto_update: ProductoUpdate, 
    db: Session = Depends(get_db)
):
    """
    Actualizar un producto existente
    
    - **producto_id**: ID del producto a actualizar
    - **producto_update**: Datos a actualizar (todos los campos son opcionales)
    """
    try:
        producto = producto_crud.update(db, producto_id, producto_update)
        if not producto:
            raise HTTPException(status_code=404, detail="Producto no encontrado")
        return producto
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/api/v1/productos/{producto_id}", status_code=204)
def eliminar_producto(producto_id: int, db: Session = Depends(get_db)):
    """
    Eliminar un producto
    
    - **producto_id**: ID del producto a eliminar
    """
    success = producto_crud.delete(db, producto_id)
    if not success:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return None
