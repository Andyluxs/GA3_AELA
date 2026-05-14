#AELA
#Bucles en Python
import pyfiglet
from colorama import init, Fore, Back, Style
init()

titulo = pyfiglet.figlet_format("ANDERSON ")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLUE)




numero = int(input("Introduce un número entero positivo: " ))
for i in range(numero, -1, -1):
 print(i, end=",")