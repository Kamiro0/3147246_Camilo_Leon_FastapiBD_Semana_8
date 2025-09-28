from fastapi import APIRouter, Depends, HTTPException, status
from app import crud, schemas
from app.database import database


router = APIRouter(tags=['Tipo A - Gestión de Datos'])

@router.get('/health')
async def health():
    return {'status': 'ok'}

# Products
@router.get('/products')
async def list_products():
    return await crud.list_products(database)

@router.post('/products', status_code=201)
async def create_product(item: schemas.ProductCreate):
    return await crud.create_product(database, item)

@router.get('/products/{product_id}')
async def get_product(product_id: int):
    p = await crud.get_product(database, product_id)
    if not p:
        raise HTTPException(status_code=404, detail='Product not found')
    return p

@router.put('/products/{product_id}')
async def update_product(product_id: int, payload: dict):
    p = await crud.get_product(database, product_id)
    if not p:
        raise HTTPException(status_code=404, detail='Product not found')
    return await crud.update_product(database, product_id, payload)

@router.delete('/products/{product_id}', status_code=204)
async def delete_product(product_id: int):
    p = await crud.get_product(database, product_id)
    if not p:
        raise HTTPException(status_code=404, detail='Product not found')
    await crud.delete_product(database, product_id)
    return None

# Customers
@router.get('/customers')
async def list_customers():
    return await crud.list_customers(database)

@router.post('/customers', status_code=201)
async def create_customer(item: schemas.CustomerCreate):
    return await crud.create_customer(database, item)

@router.get('/customers/{customer_id}')
async def get_customer(customer_id: int):
    c = await crud.get_customer(database, customer_id)
    if not c:
        raise HTTPException(status_code=404, detail='Customer not found')
    return c

# Orders
@router.post('/orders', status_code=201)
async def create_order(order: schemas.OrderCreate):
    try:
        return await crud.create_order(database, order)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get('/orders/{order_id}')
async def get_order(order_id: int):
    o = await crud.get_order(database, order_id)
    if not o:
        raise HTTPException(status_code=404, detail='Order not found')
    return o
