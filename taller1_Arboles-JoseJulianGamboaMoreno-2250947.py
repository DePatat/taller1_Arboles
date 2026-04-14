# Jose Julian Gamboa Moreno - 2250947

import time

# Clase Nodo
class Nodo:
    def __init__(self, data, padre=None):
        self.data = data
        self.padre = padre

class ArbolPadre:
    def __init__(self):
        self.nodos = []

    def buscar_nodo(self, valor):
        for n in self.nodos:
            if n.data == valor:
                return n
        return None

    def agregar_nodo(self, data, valor_padre=None):
        if not self.nodos:
            nuevo = Nodo(data)
            self.nodos.append(nuevo)
            return True
        
        padre = self.buscar_nodo(valor_padre)
        if padre:
            nuevo = Nodo(data, padre)
            self.nodos.append(nuevo)
            return True
        return False

    def obtener_peso(self):
        return len(self.nodos)

    def obtener_altura(self):
        if not self.nodos:
            return 0
        
        max_altura = 0
        for n in self.nodos:
            altura_nodo = 0
            actual = n

            while actual.padre is not None:
                actual = actual.padre
                altura_nodo += 1
            if altura_nodo > max_altura:
                max_altura = altura_nodo
        return max_altura

    def obtener_orden(self):
        if not self.nodos:
            return 0

        max_hijos = 0
        for n in self.nodos:
            hijos = sum(1 for hijo in self.nodos if hijo.padre == n)
            if hijos > max_hijos:
                max_hijos = hijos
        return max_hijos

# Menú
arbol = ArbolPadre()

while True:
    print("\n --- Gestión de Árboles ---")
    print("\n1. Ingresar un nodo")
    print("2. Consultar el peso del árbol")
    print("3. Consultar orden del árbol")
    print("4. Consultar altura del árbol")
    print("5. Salir del programa")

    try:
        option = int(input("\nElija una opción: "))
    except ValueError:
        print("Por favor, ingrese un número válido e intentelo nuevamente.")
        time.sleep(1.5)
        continue

    match option:
        case 1:
            valor = input("\nDigite el valor del nuevo nodo: ")
            if not arbol.nodos:
                arbol.agregar_nodo(valor)
                print(f"Raíz '{valor}' creada exitosamente.")
            else:
                print(f"Nodos actuales en el árbol: {[n.data for n in arbol.nodos]}")
                padre = input("Cuál nodo será el padre del nuevo nodo?: ")
                if arbol.agregar_nodo(valor, padre):
                    print(f"El nuevo nodo '{valor}' fue ingresado al árbol con su respectivo padre '{padre}' exitosamente.")
                else:
                    print("Error: El padre especificado no existe.")
            time.sleep(1.5)

        case 2:
            print(f"\nEl peso del árbol es: {arbol.obtener_peso()}")
            time.sleep(1.75)

        case 3:
            print(f"\nEl orden del árbol es: {arbol.obtener_orden()}")
            time.sleep(1.75)

        case 4:
            print(f"\nLa altura del árbol es: {arbol.obtener_altura()}")
            time.sleep(1.75)

        case 5:
            print("Saliendo del programa...")
            time.sleep(1)
            break