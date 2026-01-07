import datetime
import time

# hours = datetime.datetime.now().strftime("%H")
# minutes = datetime.datetime.now().strftime("%M")
# seconds = datetime.datetime.now().strftime("%S")
# actual_time = (now.hour, now.minute, now.second)


now = datetime.datetime.now()

def afficher_heure(tuple_time):
    # hours, minutes, seconds = tuple_time
    print(f"{tuple_time.strftime('%H:%M:%S')}", end="\r")
afficher_heure(now)

def regler_heure(heures, minutes, secondes):
    now = datetime.datetime.now()
    return now.replace(hour=heures, minute=minutes, second=secondes)

now = regler_heure(int(input("Entrez l'heure : ")), int(input("Entrez les minutes : ")), int(input("Entrez les secondes : ")))
afficher_heure(now)


def regler_alarme(hours, minutes, seconds):
    return (hours, minutes, seconds)

alarm_time = regler_alarme(int(input("Entrez l'heure : ")), int(input("Entrez les minutes : ")), int(input("Entrez les secondes : ")))


def verifier_alarme(actual_time, alarm_time):
    if (actual_time.hour, actual_time.minute, actual_time.second) == alarm_time:
        print("\nC'est l'heure")
        return True
    return False

while True:
    afficher_heure(now)
    if verifier_alarme(now, alarm_time):
        break
    time.sleep(1)
    now += datetime.timedelta(seconds=1)
