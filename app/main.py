from fastapi import FastAPI
from app.database import database, engine, metadata
from app.routers import tipo_a_routes
from app import models


metadata.create_all(bind=engine)

app = FastAPI(
    title="BreadMaster API - Gestión de Datos (Tipo A)",
    description="API para la Panadería Artesanal BreadMaster - CRUD de productos, clientes y pedidos",
    version="1.0.0"
)


app.include_router(tipo_a_routes.router, prefix="/api/v1", tags=["Tipo A"])


@app.on_event("startup")
async def startup():
    await database.connect()
    await models.init_db(database)

@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()
