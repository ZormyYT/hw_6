import colorama

print(dir(colorama))



from colorama import Fore, Back, Style

print(dir(Fore))
print(dir(Back))
print(dir(Style))



from colorama import Fore

print(Fore.RED + "Червоний текст")



from colorama import Back

print(Back.BLUE + "Синій фон")



from colorama import Style

print(Style.BRIGHT + "Яскравий текст")



from colorama import init

init()
