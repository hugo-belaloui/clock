#libraries necessary to manage time
import datetime
import time


def display_time(tuple_time): #function that takes a tuple as a parameter, format time and retrun it 
    # hours, minutes, seconds = tuple_time
    print(f"{tuple_time.strftime('%H:%M:%S')}", end="\r") #format time end="\r" to write on the same line at each print

def set_time(hours, minutes, seconds): #function that takes a tuple as a parameter
    now = datetime.datetime.now() #variable that retrieve and stores the time of the system (date and time)
    return now.replace(hour=hours, minute=minutes, second=seconds) #format and return the time according to the parameters 


def set_alarm(hours, minutes, seconds): #useless function could have been a simple tuple only here to answer the requirements of the project
    return (hours, minutes, seconds)


def verify_alarm(actual_time, alarm_time): #function to verify if the the actual time is equal to the alarm we've set previously
    if (actual_time.hour, actual_time.minute, actual_time.second) == alarm_time:
        print("C'est l'heure")
        return True
    return False

def menu(): #function that contains our main program
    now = datetime.datetime.now() 
    alarm_time = None
    temp_time = datetime.datetime.now()

    while True:
        print("1) Régler l'heure")
        print("2) Régler l'alarme")
        print("3) Lancer l'horloge")
        print("4) Quitter")

        choice = input("Votre choix : ") #we choose in the menu

        if choice == "1":
            try: 
                now = set_time(int(input("Entrez l'heure : ")), int(input("Entrez les minutes : ")), int(input("Entrez les secondes : "))) #call function and setup a timer
                temp_time = datetime.datetime.now()
                print("Heure réglée")
            except ValueError:
                print("Entrée invalid.")
        elif choice == "2":
            try:
                alarm_time = set_alarm(int(input("Entrez l'heure : ")), int(input("Entrez les minutes : ")), int(input("Entrez les secondes : "))) #call function
                print("Alarme réglée")
            except ValueError:
                print("Entrée invalide")
        elif choice == "3":
            print("Horloge lancée (Ctrl+C pour arrêter)")
            duration = datetime.datetime.now() - temp_time #variable to calculate the elapsed time since the var now has been initialized, makes the time during menu navigation dynamic
            now += duration
            try:
                while True:
                    display_time(now)
                    if verify_alarm(now, alarm_time):
                        temp_time = datetime.datetime.now() #critical for time drift to keep in memory when we left
                        break
                    time.sleep(1)
                    now += datetime.timedelta(seconds=1)
            except KeyboardInterrupt: #exception to go back to the menu 
                print("Arrêt de l'horloge")
                temp_time = datetime.datetime.now() #critical for time drift to keep in memory when we left
        elif choice == "4":
            print("fin")
            break
        else:
            print("Choix invalide")
menu()
#main py to be added
