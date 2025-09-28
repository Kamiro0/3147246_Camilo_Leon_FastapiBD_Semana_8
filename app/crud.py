from .models import products, customers, orders, order_items
from .schemas import ProductCreate, CustomerCreate, OrderCreate
from databases import Database
from sqlalchemy import select, insert, update, delete, func

async def list_products(db: Database):
    query = select(products).order_by(products.c.id.desc())
    rows = await db.fetch_all(query)
    return [dict(r) for r in rows]

async def create_product(db: Database, item: ProductCreate):
    query = insert(products).values(name=item.name, description=item.description, price=item.price, stock=item.stock, available=item.available)
    new_id = await db.execute(query)
    return {**item.model_dump(), "id": new_id}

async def get_product(db: Database, product_id: int):
    query = select(products).where(products.c.id==product_id)
    row = await db.fetch_one(query)
    return dict(row) if row else None

async def update_product(db: Database, product_id: int, data: dict):
    query = update(products).where(products.c.id==product_id).values(**data)
    await db.execute(query)
    return await get_product(db, product_id)

async def delete_product(db: Database, product_id: int):
    query = delete(products).where(products.c.id==product_id)
    await db.execute(query)
    return True

# Customers
async def list_customers(db: Database):
    query = select(customers).order_by(customers.c.id.desc())
    rows = await db.fetch_all(query)
    return [dict(r) for r in rows]

async def create_customer(db: Database, item: CustomerCreate):
    query = insert(customers).values(first_name=item.first_name, last_name=item.last_name, email=item.email, phone=item.phone)
    new_id = await db.execute(query)
    return {**item.model_dump(), "id": new_id}

async def get_customer(db: Database, customer_id: int):
    query = select(customers).where(customers.c.id==customer_id)
    row = await db.fetch_one(query)
    return dict(row) if row else None

# Orders (simple implementation)
async def create_order(db: Database, order: OrderCreate):
    # calculate total and persist order + items, return order id and details
    total = 0.0
    for it in order.items:
        p = await get_product(db, it.product_id)
        if not p:
            raise ValueError(f"Product {it.product_id} not found")
        total += p['price'] * it.quantity
    order_q = insert(orders).values(customer_id=order.customer_id, total=total, status='PENDING')
    order_id = await db.execute(order_q)
    for it in order.items:
        prod = await get_product(db, it.product_id)
        item_q = insert(order_items).values(order_id=order_id, product_id=it.product_id, quantity=it.quantity, unit_price=prod['price'])
        await db.execute(item_q)
        # decrement stock
        await db.execute(update(products).where(products.c.id==it.product_id).values(stock=products.c.stock - it.quantity))
    return {"id": order_id, "customer_id": order.customer_id, "total": total}

async def get_order(db: Database, order_id: int):
    q = select(orders).where(orders.c.id==order_id)
    row = await db.fetch_one(q)
    if not row:
        return None
    items_q = select(order_items).where(order_items.c.order_id==order_id)
    items = await db.fetch_all(items_q)
    return dict(row) | {"items": [dict(i) for i in items]}
