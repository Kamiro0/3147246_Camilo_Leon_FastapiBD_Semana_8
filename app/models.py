import sqlalchemy as sa
from sqlalchemy import MetaData, Table, Column, Integer, String, Float, Boolean, ForeignKey, DateTime, func, Text
from databases import Database

metadata = MetaData()

products = Table(
    "products",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String(200), nullable=False),
    Column("description", Text, nullable=True),
    Column("price", Float, nullable=False),
    Column("stock", Integer, nullable=False, default=0),
    Column("available", Boolean, nullable=False, default=True),
    Column("created_at", DateTime, server_default=func.now()),
    Column("updated_at", DateTime, server_default=func.now(), onupdate=func.now()),
)

customers = Table(
    "customers",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("first_name", String(100), nullable=False),
    Column("last_name", String(100), nullable=True),
    Column("email", String(200), nullable=False, unique=True),
    Column("phone", String(50), nullable=True),
    Column("created_at", DateTime, server_default=func.now()),
)

orders = Table(
    "orders",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("customer_id", Integer, ForeignKey("customers.id"), nullable=False),
    Column("total", Float, nullable=False, default=0.0),
    Column("status", String(50), nullable=False, default="PENDING"),
    Column("created_at", DateTime, server_default=func.now()),
)

order_items = Table(
    "order_items",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("order_id", Integer, ForeignKey("orders.id"), nullable=False),
    Column("product_id", Integer, ForeignKey("products.id"), nullable=False),
    Column("quantity", Integer, nullable=False),
    Column("unit_price", Float, nullable=False),
)

async def init_db(db: Database):
    engine = sa.create_engine(str(db.url))
    metadata.create_all(engine)
