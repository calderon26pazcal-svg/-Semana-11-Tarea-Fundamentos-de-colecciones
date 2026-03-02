import json
from dataclasses import dataclass
from typing import Dict, List, Set, Tuple, Optional


@dataclass
class Producto:
    _id: str
    _nombre: str
    _cantidad: int
    _precio: float

    def get_id(self) -> str:
        return self._id

    def get_nombre(self) -> str:
        return self._nombre

    def get_cantidad(self) -> int:
        return self._cantidad

    def get_precio(self) -> float:
        return self._precio

    def set_nombre(self, nombre: str) -> None:
        self._nombre = nombre

    def set_cantidad(self, cantidad: int) -> None:
        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa.")
        self._cantidad = cantidad

    def set_precio(self, precio: float) -> None:
        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        self._precio = precio

    def to_tuple(self) -> Tuple[str, str, int, float]:
        return (self._id, self._nombre, self._cantidad, self._precio)

    @staticmethod
    def from_tuple(data: Tuple[str, str, int, float]) -> "Producto":
        return Producto(data[0], data[1], int(data[2]), float(data[3]))


class Inventario:
    def __init__(self) -> None:
        self._productos: Dict[str, Producto] = {}
        self._ids: Set[str] = set()

    def anadir_producto(self, producto: Producto) -> bool:
        pid = producto.get_id()
        if pid in self._ids:
            return False
        self._productos[pid] = producto
        self._ids.add(pid)
        return True

    def eliminar_producto(self, pid: str) -> bool:
        if pid not in self._ids:
            return False
        del self._productos[pid]
        self._ids.remove(pid)
        return True

    def actualizar_producto(
        self,
        pid: str,
        nueva_cantidad: Optional[int] = None,
        nuevo_precio: Optional[float] = None
    ) -> bool:
        if pid not in self._ids:
            return False

        prod = self._productos[pid]

        if nueva_cantidad is not None:
            prod.set_cantidad(nueva_cantidad)

        if nuevo_precio is not None:
            prod.set_precio(nuevo_precio)

        return True

    def buscar_por_nombre(self, texto: str) -> List[Producto]:
        texto = texto.strip().lower()
        resultados: List[Producto] = []

        for producto in self._productos.values():
            if texto in producto.get_nombre().lower():
                resultados.append(producto)

        return resultados

    def mostrar_todos(self) -> List[Producto]:
        return [self._productos[k] for k in sorted(self._productos.keys())]

    def guardar_en_archivo(self, ruta: str) -> None:
        data = [list(p.to_tuple()) for p in self._productos.values()]
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def cargar_desde_archivo(self, ruta: str) -> None:
        try:
            with open(ruta, "r", encoding="utf-8") as f:
                data = json.load(f)

            self._productos.clear()
            self._ids.clear()

            for item in data:
                t = (item[0], item[1], int(item[2]), float(item[3]))
                producto = Producto.from_tuple(t)
                self.anadir_producto(producto)

        except FileNotFoundError:
            pass

        except (json.JSONDecodeError, ValueError, IndexError) as e:
            raise RuntimeError(f"Error al cargar inventario: {e}")


def leer_int(mensaje: str) -> int:
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Debe ingresar un número entero.")


def leer_float(mensaje: str) -> float:
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Debe ingresar un número válido.")


def imprimir_producto(p: Producto) -> None:
    print(
        f"ID: {p.get_id()} | "
        f"Nombre: {p.get_nombre()} | "
        f"Cantidad: {p.get_cantidad()} | "
        f"Precio: {p.get_precio():.2f}"
    )


def menu() -> None:
    ARCHIVO = "inventario.json"
    inventario = Inventario()
    inventario.cargar_desde_archivo(ARCHIVO)

    while True:
        print("\nSISTEMA DE GESTION DE INVENTARIO")
        print("1. Añadir producto")
        print("2. Eliminar producto por ID")
        print("3. Actualizar producto")
        print("4. Buscar producto por nombre")
        print("5. Mostrar todos los productos")
        print("6. Guardar inventario")
        print("0. Salir")

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            pid = input("ID: ").strip()
            nombre = input("Nombre: ").strip()
            cantidad = leer_int("Cantidad: ")
            precio = leer_float("Precio: ")

            try:
                producto = Producto(pid, nombre, cantidad, precio)
                if inventario.anadir_producto(producto):
                    print("Producto añadido correctamente.")
                else:
                    print("El ID ya existe.")
            except ValueError as e:
                print(f"Error: {e}")

        elif opcion == "2":
            pid = input("ID a eliminar: ").strip()
            if inventario.eliminar_producto(pid):
                print("Producto eliminado.")
            else:
                print("Producto no encontrado.")

        elif opcion == "3":
            pid = input("ID a actualizar: ").strip()

            cantidad_txt = input("Nueva cantidad (vacío si no cambia): ").strip()
            precio_txt = input("Nuevo precio (vacío si no cambia): ").strip()

            nueva_cantidad = int(cantidad_txt) if cantidad_txt else None
            nuevo_precio = float(precio_txt) if precio_txt else None

            if inventario.actualizar_producto(pid, nueva_cantidad, nuevo_precio):
                print("Producto actualizado.")
            else:
                print("Producto no encontrado.")

        elif opcion == "4":
            texto = input("Texto a buscar: ").strip()
            resultados = inventario.buscar_por_nombre(texto)

            if not resultados:
                print("No se encontraron productos.")
            else:
                for p in resultados:
                    imprimir_producto(p)

        elif opcion == "5":
            productos = inventario.mostrar_todos()

            if not productos:
                print("Inventario vacío.")
            else:
                for p in productos:
                    imprimir_producto(p)

        elif opcion == "6":
            inventario.guardar_en_archivo(ARCHIVO)
            print("Inventario guardado.")

        elif opcion == "0":
            inventario.guardar_en_archivo(ARCHIVO)
            print("Programa finalizado.")
            break

        else:
            print("Opción inválida.")


if __name__ == "__main__":
    menu()