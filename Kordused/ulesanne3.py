# Ülesanne 3: arva ära arv 0–100 kuni 10 katsega
import random

otsitav = random.randint(0, 100)
arvatud = False

print("Mõtlesin välja arvu vahemikus 0–100. Sul on 10 katset.")

for katse in range(1, 11):
    pakkumine = int(input("Katse " + str(katse) + ". Sinu pakkumine: "))
    if pakkumine == otsitav:
        print("Õige! Arvasid ära", katse, "katsega.")
        arvatud = True
        break
    elif pakkumine < otsitav:
        print("Otsitav arv on suurem.")
    else:
        print("Otsitav arv on väiksem.")

if not arvatud:
    print("Katsed said otsa. Õige arv oli", otsitav)
