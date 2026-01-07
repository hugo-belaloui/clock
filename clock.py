import datetime
import time

# hours = datetime.datetime.now().strftime("%H")
# minutes = datetime.datetime.now().strftime("%M")
# seconds = datetime.datetime.now().strftime("%S")
# actual_time = (now.hour, now.minute, now.second)


# now = datetime.datetime.now()

def afficher_heure(tuple_time):
    # hours, minutes, seconds = tuple_time
    print(f"{tuple_time.strftime('%H:%M:%S')}", end="\r")

def regler_heure(heures, minutes, secondes):
    now = datetime.datetime.now()
    return now.replace(hour=heures, minute=minutes, second=secondes)


def regler_alarme(hours, minutes, seconds):
    return (hours, minutes, seconds)


def verifier_alarme(actual_time, alarm_time):
    if (actual_time.hour, actual_time.minute, actual_time.second) == alarm_time:
        print("C'est l'heure")
        return True
    return False

def menu():
    now = datetime.datetime.now() 
    alarm_time = None

    while True:
        print("1) Régler l'heure")
        print("2) Régler l'alarme")
        print("3) Lancer l'horloge")
        print("4) Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            try: 
                now = regler_heure(int(input("Entrez l'heure : ")), int(input("Entrez les minutes : ")), int(input("Entrez les secondes : ")))
                print("Heure réglée")
            except ValueError:
                print("Entrée invalid.")
        elif choix == "2":
            try:
                alarm_time = regler_alarme(int(input("Entrez l'heure : ")), int(input("Entrez les minutes : ")), int(input("Entrez les secondes : ")))
                print("Alarme réglée")
            except ValueError:
                print("Entrée invalide")
        elif choix == "3":
            print("Horloge lancée (Ctrl+C pour arrêter)")
            try:
                while True:
                    afficher_heure(now)
                    if verifier_alarme(now, alarm_time):
                        break
                    time.sleep(1)
                    now += datetime.timedelta(seconds=1)
                    #interval
            except KeyboardInterrupt:
                print("Arrêt de l'horloge")
        elif choix == "4":
            print("fin")
            break
        else:
            print("Choix invalide")
menu()
