# Furniture Store API

Proyecto desarrollado con **FastAPI** para el bootcamp **bc-fastapi**.

## Información del proyecto

| Campo | Valor |
|---|---|
| Nombre | JISELT VALENTINA ZAMBRANO RUIZ |
| Ficha | 3407182 |
| Bootcamp | bc-fastapi |
| Dominio asignado | Tienda de muebles |
| Entidades principales | products, materials, orders, deliveries |

## Descripción

Esta API permite consultar información básica de una tienda de muebles. Incluye productos, materiales, pedidos y entregas.

## Endpoints principales

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/` | Información principal del proyecto |
| GET | `/products` | Lista productos |
| GET | `/products/{product_id}` | Consulta producto por ID |
| GET | `/materials` | Lista materiales |
| GET | `/materials/{material_id}` | Consulta material por ID |
| GET | `/orders` | Lista pedidos |
| GET | `/orders/{order_id}` | Consulta pedido por ID |
| GET | `/deliveries` | Lista entregas |
| GET | `/deliveries/{delivery_id}` | Consulta entrega por ID |
| GET | `/health` | Estado de la API |

## Filtros disponibles

```txt
/products?category=sala
/materials?type=madera
/orders?status=pendiente
/deliveries?status=en camino
```

## Ejecutar con Docker

```bash
docker compose up --build
```

Después abrir en el navegador:

```txt
http://localhost:8000/docs
```

## Ejecutar sin Docker

Instalar dependencias:

```bash
pip install "fastapi[standard]"
```

Ejecutar el proyecto:

```bash
fastapi dev src/main.py
```

Luego abrir:

```txt
http://localhost:8000/docs
```
