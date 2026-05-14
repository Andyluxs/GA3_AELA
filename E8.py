#AELA
#Bucles en Python
import pyfiglet
from colorama import init, Fore, Back, Style
init()

titulo = pyfiglet.figlet_format("ANDERSON ")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLUE)


n = int(input("Introduce un número entero positivo: "))
for i in range(1, n+1, 2):
 print(i, end=", ")
