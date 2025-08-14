
import random

numero_secreto = random.randint(0,100)
cant_intentos = 0
cant_max_intentos = 5
adivinado = False

print("Bienvenido al juego de adivinar el numero secreto")

while not adivinado:
    if not cant_intentos < cant_max_intentos:
        print("¡Game over! No has podido adivinar dentro de los 5 intentos")
        break
    numero = int(input("Intruce un número del 1 al 99: "))
    
    if numero == numero_secreto:
        print("Felicidades has adivinado el numero secreto")
        adivinado = True
    elif numero < 0:
        print("Fede gato")
    elif numero > 99:
        print("Fede gato")
    elif numero < numero_secreto:
        print("El numero es mayor al ingresado")
    else:
        print("El numero es menor al ingresado")
    
    cant_intentos +=1