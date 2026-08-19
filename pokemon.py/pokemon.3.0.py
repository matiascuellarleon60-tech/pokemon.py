import random

print("\n========================")
print("Bienvenidos a la batalla")
print("========================")

def ascuas():
    numero= random.randint(1,100)
    if numero <=20:
        print("charmander fallo el ataque")
        return 0
    elif numero <=85:
        print("¡ascuas impactó!")
        return random.randint(10,25)
    else:
        print("¡¡hiciste daño critico!!")
        return random. randint(26,40)

def lanza_llamas():
    return random. randint(10,25)

def pistola_de_agua():
    return random. randint(5,20)

def hidro_bomba():
    numero= random.randint(1,100)
    if numero <=30:
        print("squirtle fallo el ataque")
        return 0
    elif numero <=95:
        print("¡hidro bomba impactó!")
        return random.randint(20,30)
    else:
        print("¡¡hiciste daño critico!!")
        return random. randint(35,60)

def rayo_solar():
    numero= random.randint(1,100)
    if numero <=25:
        print("bulbasaur fallo el ataque")
        return 0
    elif numero <=90:
        print("¡rayo solar impactó!")
        return random.randint(15,25)
    else:
        print("¡¡hiciste daño critico!!")
        return random. randint(30,50)
    
def latigo_cepa():
    return random. randint(5,25)

def calcular_tipo(tipo_atacante,tipo_defensor,daño):
    if tipo_atacante == "fuego" and tipo_defensor == "planta":
        print("¡El ataque es super efectivo!")
        daño *= 1.5
    elif tipo_atacante == "planta" and tipo_defensor == "agua":
        print("¡El ataque es super efectivo!")
        daño *= 1.5

    elif tipo_atacante == "agua" and tipo_defensor == "fuego":
        print("¡El ataque es super efectivo!")
        daño *= 1.5

    return daño

pokemones ={
    "charmander":{
        "vida": 100,
        "tipo": "fuego",
        "ataques":{
            "ascuas": ascuas,
            "lanza llamas": lanza_llamas
        }
    },
    "squirtle":{
        "vida": 130,
        "tipo":"agua",
        "ataques":{
            "pistola de agua": pistola_de_agua,
            "hidro bomba": hidro_bomba
        }
    },
    "bulbasaur":{
        "vida": 120,
        "tipo":"planta",
        "ataques":{
            "rayo solar": rayo_solar,
            "latigo cepa": latigo_cepa
        }
    },
}
def turno(jugador,pokemon,pokemon_enemigo,vida_enemigo):

    print("\n==========",jugador,"==========")

    ataques= pokemones[pokemon]["ataques"]

    print("Elige un ataque:")

    for nombre in ataques:
        print("-",nombre)

    eleccion = input().lower()

    if eleccion in ataques:

        daño= ataques[eleccion]()

        tipo_atacante = pokemones[pokemon]["tipo"]
        tipo_defensor = pokemones[pokemon_enemigo]["tipo"]

        daño = calcular_tipo(tipo_atacante,tipo_defensor,daño)

        vida_enemigo -= daño
        vida_enemigo= max(0,vida_enemigo)

        print("Hiciste",daño,"de daño")

    else:
        print("Ataque no valido")

    return vida_enemigo

while True:

    pokemon_j_1= input("\nJugador 1 elige un pokemon:\n1.charmander\n2.bulbasaur\n3.squirtle\n").lower()
    pokemon_j_2= input("\nJugador 2 elige un pokemon:\n1.charmander\n2.bulbasaur\n3.squirtle\n").lower()

    if pokemon_j_1 in pokemones and pokemon_j_2 in pokemones:
        break

    else:
        print("Pokemon no valido")

vida_j_1= pokemones[pokemon_j_1]["vida"]
vida_j_2= pokemones[pokemon_j_2]["vida"]

def vida():
    print("\n================================================")
    print("Jugador 1",pokemon_j_1,"tiene",vida_j_1,"de vida")
    print("Jugador 2",pokemon_j_2,"tiene",vida_j_2,"de vida")
    print("================================================")

while vida_j_1 > 0 and vida_j_2 > 0 :
    vida()

    vida_j_2 = turno("jugador 1",pokemon_j_1,pokemon_j_2,vida_j_2)

    if vida_j_2 <= 0:
        print("jugador 2 ha muerto")
        print("==============")
        print("Jugador 1 gana")
        print("==============")
        break

    vida_j_1 = turno("jugador 2",pokemon_j_2,pokemon_j_1,vida_j_1)

    if vida_j_1 <= 0:
        print("jugador 1 ha muerto")
        print("==============")
        print("Jugador 2 gana")
        print("==============")
        break
