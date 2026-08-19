import random

vida_j1 = 100
vida_j2 = 100

print("⚔️ BATALLA 2 JUGADORES ⚔️")

while vida_j1 > 0 and vida_j2 > 0:

    print("\n====================")
    print("Vida Jugador 1:", vida_j1)
    print("Vida Jugador 2:", vida_j2)
    print("====================")

    # --- TURNO JUGADOR 1 ---
    print("\n🎮 JUGADOR 1")
    print("1. Atacar")
    print("2. Ataque fuerte")

    op1 = input("Jugador 1 elige: ")

    if op1 == "1":
        dano = random.randint(10, 20)
        vida_j2 -= dano
        print("Jugador 1 hizo", dano, "de daño")

    elif op1 == "2":
        if random.randint(1, 100) <= 60:
            dano = random.randint(20, 35)
            vida_j2 -= dano
            print("¡Ataque fuerte de J1!", dano, "de daño")
        else:
            print("Jugador 1 falló el ataque")

    # --- VER SI J2 YA PERDIÓ ---
    if vida_j2 <= 0:
        break

    # --- TURNO JUGADOR 2 ---
    print("\n🎮 JUGADOR 2")
    print("1. Atacar")
    print("2. Ataque fuerte")

    op2 = input("Jugador 2 elige: ")

    if op2 == "1":
        dano = random.randint(10, 20)
        vida_j1 -= dano
        print("Jugador 2 hizo", dano, "de daño")

    elif op2 == "2":
        if random.randint(1, 100) <= 60:
            dano = random.randint(20, 35)
            vida_j1 -= dano
            print("¡Ataque fuerte de J2!", dano, "de daño")
        else:
            print("Jugador 2 falló el ataque")

# --- RESULTADO FINAL ---
print("\n====================")

if vida_j1 > 0:
    print("🏆 GANA JUGADOR 1")
else:
    print("🏆 GANA JUGADOR 2")