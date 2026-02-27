from usuario import Usuario
from carro import Carro
from parqueadero import Parqueadero

# Datos del usuario 
nombre = input("Ingrese nombre del cliente: ")
cedula = int(input("Ingrese cédula del cliente: "))
tipo_usuario = input("Ingrese tipo de cliente: ")

usuario = Usuario(nombre, cedula, tipo_usuario)

# Datos del carro 
placa = input("Ingrese placa del carro: ")
tipo = input("Ingrese el tipo del carro: ")
color = input("Ingrese color del carro: ")
puesto = int(input("Ingrese el número de puesto: "))

carro = Carro(placa, tipo, color, puesto)

# Crear objeto parqueadero 
parqueadero = Parqueadero("", "", "ocupado", usuario, carro)

# Registrar entrada 
parqueadero.registrar_entrada()

# Preguntar salida
registrar_salida = input("¿Desea ingresar la salida de un carro? si/no ")

if registrar_salida.lower() == "si":
    puesto_buscar = int(input("Ingrese el número del puesto del carro para dar salida: "))
    parqueadero.registrar_salida(puesto_buscar)
elif registrar_salida.lower() == "no":
    print("No se registrará la salida de ningún carro.")
else:
    print("Opción inválida.")

# Mostrar tabla
parqueadero.mostrar_info_p()