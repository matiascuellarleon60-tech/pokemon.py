import random

print("\n=======================")
print("Bienvenidos a la batalla")
print("=======================")

def lanza_llamas():
    return random.randint(10,25)

def ascuas():
    numero = random.randint(1,10)
    if numero <= 2:
        print("Ascuas fallo")
        return 0
    elif numero >= 7:
        print("¡Ascuas impactó!")
        return random. randint (15,30)
    else:
        print("¡¡Hiciste daño critico!!")
        return random. randint (30,40)
    
def latigo_cepa():
    return random.randint(5,20)

def rayo_solar():
    numero_2 = random.randint(1,10)
    if numero_2 <= 3:
        print("rayo solar fallo")
        return 0
    elif numero_2 >= 8:
        print("¡rayo solar impactó!")
        return random. randint (15,30)
    else:
        print("¡¡Hiciste daño critico!!")
        return random. randint (35,40)
    
def hidro_bomba():
    numero_3 = random.randint(1,10)
    if numero_3 <= 4:
        print("hidro bomba fallo")
        return 0
    elif numero_3 >= 9:
        print("¡hidro bomba impactó!")
        return random. randint (15,30)
    else:
        print("¡¡Hiciste daño critico!!")
        return random. randint (35,50)
    
def pistola_de_agua():
    return random.randint(5,25)
    
def impactrueno():
    numero_4 = random.randint(1,10)
    if numero_4 <= 2:
        print(" impactrueno fallo")
        return 0
    elif numero_4 >= 9:
        print("¡impactrueno acertó!")
        return random. randint (20,35)
    else:
        print("¡¡Hiciste daño critico!!")
        return random. randint (40,50)

def cola_de_hierro():
    return random.randint(20,30)
    
def golpes_furia():
    numero_5= random. randint(1,3)
    if numero_5 == 1:
        print("meowth hizo 1 arañazo")
        return random. randint(15,25)
    elif numero_5 == 2:
        print("¡meowth hizo 2 arañazos!")
        return random.randint(15,25)*2
    else:
        print("¡¡meowth hizo 3 arañazos!!")
        return random. randint(15,25)*3

def dia_de_pago():
    numero_6 = random.randint(1,10)
    if numero_6 <= 2:
        print(" dia de pago fallo")
        return 0
    elif numero_6 >= 8:
        print("¡dia de pago acertó!")
        return random. randint (30,35)
    else:
        print("¡¡Hiciste daño critico!!")
        return random. randint (45,55)

pokemones = {
    "charmander":{
        "vida": 100,
        "ataques":{"ascuas": ascuas,
            "lanza llamas":lanza_llamas 
        }
    },
    "bulbasaur": {
        "vida": 120,
        "ataques":{
            "latigo cepa": latigo_cepa,
            "rayo solar": rayo_solar
        }
    },
    "squirtle" : {
        "vida": 130,
        "ataques":{
            "pistola de agua": pistola_de_agua,
            "hidro bomba": hidro_bomba
        }
    },
    "pikachu" : {
        "vida": 90,
        "ataques":{
            "cola de hierro":cola_de_hierro,
            "impactrueno": impactrueno
        }
    },
    "meowth": {
        "vida": 80,
        "ataques":{
            "golpes furia": golpes_furia,
            "dia de pago": dia_de_pago
        }
    }
}

while True:

    pokemon_jugador_1 = input("\nJugador 1 elige un pokemon:\n1.charmander\n2.bulbasaur\n3.squirtle\n4.pikachu\n5.meowth\n").lower()
    pokemon_jugador_2 = input("\nJugador 2 elige un pokemon:\n1.charmander\n2.bulbasaur\n3.squirtle\n4.pikachu\n5.meowth\n").lower()
    if pokemon_jugador_1 in pokemones and pokemon_jugador_2 in pokemones:
        break

vida_jugador_1 = pokemones[pokemon_jugador_1]["vida"]
vida_jugador_2 = pokemones[pokemon_jugador_2]["vida"]

def vida ():
    print("\n============================================================")
    print("Jugador 1",pokemon_jugador_1,"tiene",vida_jugador_1,"de vida")
    print("Jugador 2",pokemon_jugador_2,"tiene",vida_jugador_2,"de vida")
    print("============================================================")

def turno(jugador,pokemon,vida_enemigo):
    
    print("\n==========",jugador,"==========")
    
    ataques= pokemones[pokemon]["ataques"]
    
    print("\nElige un ataque:")

    for nombre in ataques:
        print("-",nombre)
    
    eleccion= input().lower()

    if eleccion in ataques:

        daño = ataques[eleccion]()
        vida_enemigo -= daño

        vida_enemigo= max(0,vida_enemigo)

        print("Hiciste",daño,"de daño")

    else:
        print("Ataque no valido") 

    return vida_enemigo

while vida_jugador_1 > 0 and vida_jugador_2 > 0:
    
    vida()
    
    vida_jugador_2 = turno("turno del jugador 1",pokemon_jugador_1,vida_jugador_2)

    vida_jugador_1 = turno("turno del jugador 2",pokemon_jugador_2,vida_jugador_1)

    if vida_jugador_1 <= 0:
        print("El jugador 1 ha muerto")
        print("==============")
        print("Jugador 2 gana")
        print("==============")
        break
    elif vida_jugador_2 <= 0:
        print("El jugador 2 ha muerto")
        print("==============")
        print("Jugador 1 gana")
        print("==============")
        break