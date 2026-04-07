# Jose Julian Gamboa Moreno - 2250947

class Nodo:
  def __init__(self, data):
    self.data = data
    self.izquierda = None
    self.derecha = None
    
class Arbol:
  def __init__(self):
    self.cabeza = None
    self.counter = 0
    
  def agregar(self, data):
    nuevo_nodo = Nodo(data)
    
    if self.cabeza is None:
      self.cabeza = nuevo_nodo
      
    
  

while True:
  print("\n---Arboles usando listas enlazadas---")
  print("\n1. Cree el árbol")
  print("2. Consulte el peso del árbol")
  print("3. Orden")
  print("4. Consulte la altura del árbol")
  print("5. Salir del programa")

  try:
    option = int(input("\nDigite el número de la opción deseada: "))
  except ValueError:
    print("El valor ingresado no es valido, por favor intentelo nuevamente.")
    time.sleep(1.75)
    continue

  match option:
    case 1:
      print("\n---Ingrese un nodo---")
      while True:

    case 2:
      print("\n---Peso del árbol---\n")
      queue.pasarSolicitud()
    
    case 3:
      print("\n---Orden---\n")
      queue.showQueue()
      time.sleep(.5)
      
    case 4:
      print("\n---Altura del árbol---")
    
    case 5:
      print("\nSaliendo del programa...")
      time.sleep(2)
      break

    case _:
      print("\nPor favor ingrese una opción valida e intentelo nuevamente.")
      time.sleep(1.75)