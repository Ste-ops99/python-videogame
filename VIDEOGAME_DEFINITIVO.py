import random


eroe = {
    "nome": "Eroe",
    "ps": 30,
    "ps_max": 30,
    "pm": 12,
    "pm_max": 12
}

lista_nemici = [
    {"nome": "Slime", "ps": 12, "ps_max": 12, "pm": 0, "pm_max": 0},
    {"nome": "Soldascheletro", "ps": 20, "ps_max": 20, "pm": 4, "pm_max": 4},
    {"nome": "Zoma", "ps": 35, "ps_max": 35, "pm": 10, "pm_max": 10}
]

comandi = {
    "attacco": ("attacco", "a", "at", "atk"),
    "cura": ("cura", "heal", "cast", "c"),
    "fuga": ("fuggi", "tenta la fuga", "scappa", "s"),
    "difesa": ("difesa", "def", "proteggiti", "d"),
    "abilita": ("abilità", "abilita", "tecnica", "azione", "ab")
}

inventario = {
    "pozioni": 3
}

storico = []  

def mostra_stato(eroe, nemico, inventario):
    print("\nPS Eroe:", eroe["ps"], "/", eroe["ps_max"], "| PM Eroe:", eroe["pm"], "/", eroe["pm_max"], "| Pozioni:", inventario["pozioni"])
    print("PS", nemico["nome"], ":", nemico["ps"], "/", nemico["ps_max"], "| PM:", nemico["pm"], "/", nemico["pm_max"])


def turno_giocatore(eroe, nemico, primo_turno, inventario, storico, numero_turno):

    difesa = 0

    if primo_turno == 1:
        mossa = input("Un nemico si sta avvicinando, sta per iniziare una battaglia!\nChe fai? [Attacco] [Cura] [Tenta la fuga] [Difesa] [Abilità]\n> ")
    else:
        mossa = input("La battaglia infuria!\nChe fai? [Attacco] [Cura] [Tenta la fuga] [Difesa] [Abilità]\n> ")

    mossa = mossa.lower().strip()

    if mossa in comandi["attacco"]:
        danno = random.randint(0, 6)
        nemico["ps"] = nemico["ps"] - danno
        print("Danno effettuato:", danno)
        storico.append((numero_turno, "Eroe attacca", danno))

        if danno == 6:
            critico = random.randint(1, 3)
            nemico["ps"] = nemico["ps"] - critico
            print("Ottimo colpo! Extra danni:", critico)
            storico.append((numero_turno, "Colpo critico eroe", critico))

        if danno == 0:
            print("Nemico mancato!")
            storico.append((numero_turno, "Eroe manca", 0))

        if nemico["ps"] < 0:
            nemico["ps"] = 0

    elif mossa in comandi["cura"]:
        if inventario["pozioni"] <= 0:
            print("Non hai più pozioni!")
            storico.append((numero_turno, "Cura fallita: pozioni finite", 0))
            return 0, False

        if eroe["pm"] < 4:
            print("Non hai abbastanza PM!")
            storico.append((numero_turno, "Cura fallita: PM insufficienti", 0))
            return 0, False

        cura = random.randint(1, 8)
        eroe["ps"] = eroe["ps"] + cura
        eroe["pm"] = eroe["pm"] - 4
        inventario["pozioni"] = inventario["pozioni"] - 1

        if eroe["ps"] > eroe["ps_max"]:
            eroe["ps"] = eroe["ps_max"]

        print("Recuperi", cura, "PS")
        print("Pozioni rimaste:", inventario["pozioni"])
        storico.append((numero_turno, "Eroe si cura", cura))

    elif mossa in comandi["fuga"]:
        fuga = random.randint(0, 7)
        if fuga > 3:
            print("Scampato pericolo!")
            storico.append((numero_turno, "Eroe fugge con successo", fuga))
            return 0, True
        else:
            print("Il nemico ti ha circondato!")
            storico.append((numero_turno, "Fuga fallita", fuga))

    elif mossa in comandi["difesa"]:
        difesa = 4
        print("L'Eroe si difende!")
        storico.append((numero_turno, "Eroe si difende", difesa))

    elif mossa in comandi["abilita"]:
        if eroe["pm"] < 8:
            print("Non hai abbastanza PM!")
            storico.append((numero_turno, "Abilita fallita: PM insufficienti", 0))
            return 0, False

        danno_abilita = 12
        eroe["pm"] = eroe["pm"] - 8
        nemico["ps"] = nemico["ps"] - danno_abilita

        if nemico["ps"] < 0:
            nemico["ps"] = 0

        print("L'eroe usa la sua tecnica segreta!")
        print("Danni inflitti:", danno_abilita)
        storico.append((numero_turno, "Eroe usa abilita", danno_abilita))

    else:
        print("Mossa non valida")
        return turno_giocatore(eroe, nemico, primo_turno, inventario, storico, numero_turno)

    return difesa, False


def turno_nemico(eroe, nemico, difesa, storico, numero_turno):

    if nemico["ps"] <= 0:
        return

    print("\nIl", nemico["nome"], "attacca!")

    
    if nemico["nome"] == "Slime":
        danno_nemico = random.randint(2, 4)

    elif nemico["nome"] == "Soldascheletro":
        danno_nemico = random.randint(4, 7)

    else:
        
        danno_nemico = random.randint(6, 10)

        
        if nemico["pm"] >= 5:
            magia = random.randint(0, 1)
            if magia == 1:
                print("Zoma lancia una magia oscura!")
                danno_nemico = danno_nemico + 5
                nemico["pm"] = nemico["pm"] - 5
                storico.append((numero_turno, "Zoma usa magia oscura", 5))

    
    danno_nemico = danno_nemico - difesa
    if danno_nemico < 0:
        danno_nemico = 0

    eroe["ps"] = eroe["ps"] - danno_nemico
    if eroe["ps"] < 0:
        eroe["ps"] = 0

    print("Danno subito:", danno_nemico)
    storico.append((numero_turno, "Nemico attacca", danno_nemico))


def turno_singolo(eroe, nemico, primo_turno, inventario, storico, numero_turno):

    mostra_stato(eroe, nemico, inventario)

    difesa, fuga = turno_giocatore(eroe, nemico, primo_turno, inventario, storico, numero_turno)

    if fuga:
        return True

    if nemico["ps"] <= 0:
        print("\nHai sconfitto", nemico["nome"], "!")
        storico.append((numero_turno, "Nemico sconfitto", 0))
        return True

    turno_nemico(eroe, nemico, difesa, storico, numero_turno)

    return False




numero_turno = 1

for nemico in lista_nemici:

    primo_turno = 1

    while eroe["ps"] > 0 and nemico["ps"] > 0:

        fine_turno = turno_singolo(eroe, nemico, primo_turno, inventario, storico, numero_turno)
        primo_turno = 0
        numero_turno = numero_turno + 1

        if fine_turno:
            break

    if eroe["ps"] <= 0:
        print("\nSei stato sconfitto...")
        break
    
    if eroe["ps"] > 0:
        recupero = 5
        eroe["ps"] = eroe["ps"] + recupero
        if eroe["ps"] > eroe["ps_max"]:
            eroe["ps"] = eroe["ps_max"]
        print("\nDopo la battaglia recuperi", recupero, "PS")
        storico.append((numero_turno, "Recupero post-battaglia", recupero))
        numero_turno = numero_turno + 1

if eroe["ps"] > 0:
    print("\nHai sconfitto tutti i nemici! Vittoria totale!")

print("\n--- STORICO DELLA PARTITA ---")
for evento in storico:
    
    print("Turno", evento[0], "-", evento[1], "-", evento[2])