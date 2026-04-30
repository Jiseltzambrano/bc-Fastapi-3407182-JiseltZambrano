from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="Furniture Store API",
    description="API para gestionar una tienda de muebles. Proyecto de JISELT VALENTINA ZAMBRANO RUIZ - Ficha 3407182.",
    version="1.0.0",
)

# ============================================
# INFORMACIÓN DEL PROYECTO
# ============================================

PROJECT_INFO = {
    "student": "JISELT VALENTINA ZAMBRANO RUIZ",
    "ficha": "3407182",
    "bootcamp": "bc-fastapi",
    "domain": "Tienda de muebles",
    "main_entities": ["products", "materials", "orders", "deliveries"],
}

# ============================================
# DATOS DE EJEMPLO
# ============================================

products = [
    {
        "id": 1,
        "name": "Sofá moderno",
        "category": "sala",
        "price": 1200000,
        "stock": 5,
        "material_id": 2,
    },
    {
        "id": 2,
        "name": "Mesa de comedor",
        "category": "comedor",
        "price": 850000,
        "stock": 3,
        "material_id": 1,
    },
    {
        "id": 3,
        "name": "Cama doble",
        "category": "habitacion",
        "price": 950000,
        "stock": 4,
        "material_id": 1,
    },
    {
        "id": 4,
        "name": "Silla auxiliar",
        "category": "oficina",
        "price": 280000,
        "stock": 10,
        "material_id": 3,
    },
]

materials = [
    {
        "id": 1,
        "name": "Madera roble",
        "type": "madera",
        "supplier": "Maderas del Norte",
    },
    {
        "id": 2,
        "name": "Tela lino",
        "type": "tela",
        "supplier": "Textiles Colombia",
    },
    {
        "id": 3,
        "name": "Metal cromado",
        "type": "metal",
        "supplier": "Metales Andinos",
    },
]

orders = [
    {
        "id": 1,
        "customer": "Carlos Perez",
        "product_id": 1,
        "quantity": 1,
        "status": "pendiente",
        "total": 1200000,
    },
    {
        "id": 2,
        "customer": "Laura Gomez",
        "product_id": 2,
        "quantity": 2,
        "status": "pagado",
        "total": 1700000,
    },
    {
        "id": 3,
        "customer": "Andres Torres",
        "product_id": 4,
        "quantity": 4,
        "status": "en preparacion",
        "total": 1120000,
    },
]

deliveries = [
    {
        "id": 1,
        "order_id": 1,
        "address": "Bogota, Colombia",
        "status": "programada",
        "delivery_date": "2026-04-28",
    },
    {
        "id": 2,
        "order_id": 2,
        "address": "Soacha, Colombia",
        "status": "en camino",
        "delivery_date": "2026-04-25",
    },
    {
        "id": 3,
        "order_id": 3,
        "address": "Chia, Colombia",
        "status": "pendiente",
        "delivery_date": "2026-04-30",
    },
]

# ============================================
# ENDPOINT PRINCIPAL
# ============================================

@app.get("/")
async def root() -> dict:
    """Muestra la información principal de la API."""
    return {
        "message": "Bienvenido a Furniture Store API",
        "project": PROJECT_INFO,
        "documentation": "/docs",
    }

# ============================================
# PRODUCTS
# ============================================

@app.get("/products")
async def get_products(category: str | None = None) -> list[dict]:
    """Lista los productos. Permite filtrar por categoría."""
    if category:
        return [
            product for product in products
            if product["category"].lower() == category.lower()
        ]
    return products


@app.get("/products/{product_id}")
async def get_product(product_id: int) -> dict:
    """Consulta un producto por su ID."""
    for product in products:
        if product["id"] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Producto no encontrado")

# ============================================
# MATERIALS
# ============================================

@app.get("/materials")
async def get_materials(type: str | None = None) -> list[dict]:
    """Lista los materiales. Permite filtrar por tipo."""
    if type:
        return [
            material for material in materials
            if material["type"].lower() == type.lower()
        ]
    return materials


@app.get("/materials/{material_id}")
async def get_material(material_id: int) -> dict:
    """Consulta un material por su ID."""
    for material in materials:
        if material["id"] == material_id:
            return material
    raise HTTPException(status_code=404, detail="Material no encontrado")

# ============================================
# ORDERS
# ============================================

@app.get("/orders")
async def get_orders(status: str | None = None) -> list[dict]:
    """Lista los pedidos. Permite filtrar por estado."""
    if status:
        return [
            order for order in orders
            if order["status"].lower() == status.lower()
        ]
    return orders


@app.get("/orders/{order_id}")
async def get_order(order_id: int) -> dict:
    """Consulta un pedido por su ID."""
    for order in orders:
        if order["id"] == order_id:
            return order
    raise HTTPException(status_code=404, detail="Pedido no encontrado")

# ============================================
# DELIVERIES
# ============================================

@app.get("/deliveries")
async def get_deliveries(status: str | None = None) -> list[dict]:
    """Lista las entregas. Permite filtrar por estado."""
    if status:
        return [
            delivery for delivery in deliveries
            if delivery["status"].lower() == status.lower()
        ]
    return deliveries


@app.get("/deliveries/{delivery_id}")
async def get_delivery(delivery_id: int) -> dict:
    """Consulta una entrega por su ID."""
    for delivery in deliveries:
        if delivery["id"] == delivery_id:
            return delivery
    raise HTTPException(status_code=404, detail="Entrega no encontrada")

# ============================================
# HEALTH CHECK
# ============================================

@app.get("/health")
async def health_check() -> dict[str, str]:
    """Verifica el estado de la API."""
    return {
        "status": "healthy",
        "service": "furniture-store-api",
        "version": "1.0.0",
    }
