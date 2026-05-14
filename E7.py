#AELA

#Bucles en Python
import pyfiglet
from colorama import init, Fore, Back, Style
init()

titulo = pyfiglet.figlet_format("ANDERSON ")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLUE)

edad = int(input("¿Cuantos años tienes? "))
for i in range(edad):
 print("Has cumplido " + str(i+1) + " años")











