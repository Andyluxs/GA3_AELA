#AELA
#Bucles en Python
import pyfiglet
from colorama import init, Fore, Back, Style
init()

titulo = pyfiglet.figlet_format("ANDERSON ")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLUE)

print("\n --- PROGRAMA 1: Registro de Asistencia ---")
# Pedimos la cantidad de empleados
total_empleados = int(input("Ingrese el número de empleados a registrar: "))
# Inicializamos el contador
contador = 0
# Lista para almacenar los nombres
asistentes = []

#Inicia el bucle while
while contador < total_empleados:
#Solicitamos el nombre
    nombre = input(f"Ingrese el nombre del empleado #{contador + 1}: ")

# Agregamos a la lista
    asistentes.append(nombre)

# Confirmación de registro
    print(f"{nombre} ha sido registrado. ")

# Incrementamos el contador
    contador += 1

# Mostramos los empleados registrados
print("\nListado completo:")
for persona in asistentes:
        print("- "+ persona)




