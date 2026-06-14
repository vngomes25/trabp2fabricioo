from fastapi import FastAPI
from .database import Base, engine
from .routers import products

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Produtos",
    description="API REST para gerenciamento de produtos - P2",
    version="1.0.0",
)

app.include_router(products.router)


@app.get("/")
def root():
    return {"message": "API de Produtos funcionando!"}
