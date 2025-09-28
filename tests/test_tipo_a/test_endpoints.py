import pytest
from app import models
from app.main import database
import asyncio

@pytest.mark.asyncio
async def test_health(client):
    r = await client.get('/api/v1/health')
    assert r.status_code == 200
    assert r.json() == {'status': 'ok'}

@pytest.mark.asyncio
async def test_products_crud(client):

    payload = {'name': 'Pan integral', 'description': 'Pan sano', 'price': 2.5, 'stock': 10, 'available': True}
    r = await client.post('/api/v1/products', json=payload)
    assert r.status_code == 201
    created = r.json()
    assert created['name'] == payload['name']
    pid = created['id']

    r = await client.get(f'/api/v1/products/{pid}')
    assert r.status_code == 200

    r = await client.put(f'/api/v1/products/{pid}', json={'price': 3.0})
    assert r.status_code == 200
    data = r.json()
    assert data['price'] == 3.0

    r = await client.delete(f'/api/v1/products/{pid}')
    assert r.status_code == 204

@pytest.mark.asyncio
async def test_customers_and_orders(client):
    cust = {'first_name': 'Juan', 'last_name': 'Perez', 'email': 'juan@example.com', 'phone': '3001112222'}
    r = await client.post('/api/v1/customers', json=cust)
    assert r.status_code == 201
    created = r.json()
    cid = created['id']

    prod = {'name': 'Baguette', 'description': 'Clasica', 'price': 1.5, 'stock': 20, 'available': True}
    r = await client.post('/api/v1/products', json=prod)
    pid = r.json()['id']

    order = {'customer_id': cid, 'items': [{'product_id': pid, 'quantity': 2}]}
    r = await client.post('/api/v1/orders', json=order)
    assert r.status_code == 201
    created_order = r.json()
    assert created_order['total'] == 1.5 * 2
    oid = created_order['id']

    r = await client.get(f'/api/v1/orders/{oid}')
    assert r.status_code == 200
