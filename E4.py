#AELA

#Bucles en Python
import pyfiglet
from colorama import init, Fore, Back, Style
init()

titulo = pyfiglet.figlet_format("ANDERSON ")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLUE)

# Mostramos un titulo descriptivo para que el usuario sepa de qué trata el programa
print("\n --- PROGRAMA 4: Carga de Servidores (anidado) --- ")

# Solicitamos al usuario la cantidad de servidores que desea simular
# input() captura la ontrada del usuario como texto, int() lo convierte a número entero
servidores = int(input("¿Cuantos servidores desea simvlar ?: "))

# Solicitamos al usuario la cantidad de procesos por cada servidor
procesos = int(input ("¿Cuantos procesos por servidor ?: "))

# Iniciamos un bucle for para recorrer cada servidor, desde 1 hasta la cantidad indicada
for i in range(1, servidores + 1):

    # Mostramos el numero del servidor actual
    print(f"\nServidor #{i}:")

    # Iniciamos un segundo bucle (anidado) para los procesos de cada servidor
    # Este bucle se ejecuta completo por cada iteración del bucle exterior (cada servidor)
    for j in range(1, procesos + 1):
        # Mostramos un mensaje que indica que el proceso se esta cargando
        # Usamos sangria en el print para mostrar jerarquia visual
        print(f" Cargando proceso {j} ... ")










