# Sistema Avanzado de Gestión de Inventario (POO + Colecciones + Archivos)

## Descripción
Sistema en consola para gestionar un inventario usando Programación Orientada a Objetos,
colecciones (listas, diccionarios, conjuntos, tuplas) y persistencia en archivos (JSON).

## Colecciones utilizadas
- **dict**: id -> Producto (búsqueda rápida por ID)
- **set**: IDs existentes (validación de unicidad)
- **list**: resultados de búsqueda por nombre y listado de productos
- **tuple**: serialización de Producto (id, nombre, cantidad, precio)

## Persistencia
- Archivo `inventario.json` para guardar y cargar el inventario.

## Ejecución
```bash
python main.py