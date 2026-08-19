#nombre= "matias"
#apellido= "cuellar"
#nombreCompleto= "hola " + nombre + " " + apellido  + "leon "
#print("hola " + nombre)
#print(type(nombre))
#print(nombreCompleto)

#edad= 12
#edad = edad + 1
#edad += 1
#print("tu edad es: " + str(edad))

#altura = 180.5
#print("tu altura es: " + str(altura))

#humano = False
#print( "eres un humano?: " + str)

#nombre = input("¿cual es tu nombre? ")
#edad= int(input("¿cuantos años tienes? "))
#edad= edad + 1

#print("hola " + nombre)
#print("tienes " + str(edad) + " años") 


#mport math

#pi= 3.14

#x= 1
#y= 2
#z= 3

#print(round(pi))
#print(math.ceil(pi))
#print(min(x ,y ,z ))
#print(max(x,y,z))

#nombre= "Matias Cuellar"
#primer_nombre= nombre[:6]
#apellido= nombre[7:]
#nombre_dos= nombre[::14]
#nombre_invertido= nombre[::-1]
#website= "http://www.wikipedia.com"
#slice= slice(11,-4)

#print(website[slice])

#edad = int(input("¿cuantos años tienes? "))
#if edad >= 18:
   # print("eres mayor de edad!")

#else:
   # print("eres menor de edad!")



import random

print("===== ADIVINA EL NÚMERO =====")

dificultad = input("elige la dificultad (facil o dificil): ").lower()

if dificultad == "facil":
    numero_secreto = random.randint(1, 10)
else:
    numero_secreto = random.randint(1, 100)

intentos = 0
max_intentos = 5

while intentos < max_intentos:

    intento = int(input("elige un número: "))
    intentos += 1

    if intento == numero_secreto:
        print("¡Felicitaciones ganaste!")
        print("Número de intentos:", intentos)
        break

    elif intento < numero_secreto:
        print("El número es más grande")

    else:
        print("El número es más pequeño")

    print("Te quedan:", max_intentos - intentos, "intentos")

if intento != numero_secreto:
    print("Perdiste 😢")
    print("El número era:", numero_secreto)
