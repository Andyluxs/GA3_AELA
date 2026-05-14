#AELA

#Bucles en Python
import pyfiglet
from colorama import init, Fore, Back, Style
init()

titulo = pyfiglet.figlet_format("ANDERSON ")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLUE)

# Mostramos un titulo para identificar el proposito del programa en consola
print("\n --- PROGRAMA 5: Puestos por Departamento (anidado) --- ")
# Solicitamos al usuario la cantidad total de departamentos a ingresar
# input() devuelve una cadena, asi que usamos int() para convertirlo a número entero
departamentos = int(input("¿Cuantos departamentos hay ?: "))
# Creamos una lista vacia donde almacenaremos los nombres de los departamentos
nombres_departamentos = []
# Iniciamos un bucle for que se repite una vez por cada departamento
for i in range(departamentos):
    # Solicitamos el nombre del departamento actual
    #Mostramos el numero usando i + 1 (porque range empieza desde
    nombre = input(f"Nombre del departamento #{i + 1}: ")

    # Agregamos el nombre del departamento a la lista creada anteriormente
    nombres_departamentos.append (nombre)

    # Solicitamos al usuario cuántos puestos hay dentro de este departamento
    puestos = int(input(f"¿Cuantos puestos tiene {nombre} ?: "))

    # Mostramos un subtitulo antes de listar los puestos del departamento
    print(f"\nPuestos en {nombre}:")

