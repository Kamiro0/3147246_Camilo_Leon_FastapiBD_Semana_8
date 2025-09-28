from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional

class ProductBase(BaseModel):
    name: str = Field(..., example="Pan de masa madre")
    description: Optional[str] = None
    price: float = Field(..., ge=0)
    stock: int = Field(0, ge=0)
    available: bool = True

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: int
    model_config = { "from_attributes": True }

class CustomerBase(BaseModel):
    first_name: str
    last_name: Optional[str] = None
    email: EmailStr
    phone: Optional[str] = None

class CustomerCreate(CustomerBase):
    pass

class Customer(CustomerBase):
    id: int
    model_config = { "from_attributes": True }

class OrderItemCreate(BaseModel):
    product_id: int
    quantity: int = Field(..., ge=1)

class OrderCreate(BaseModel):
    customer_id: int
    items: List[OrderItemCreate]

class OrderItem(BaseModel):
    id: int
    order_id: int
    product_id: int
    quantity: int
    unit_price: float
    model_config = { "from_attributes": True }

class Order(BaseModel):
    id: int
    customer_id: int
    total: float
    status: str
    items: List[OrderItem] = []
    model_config = { "from_attributes": True }
