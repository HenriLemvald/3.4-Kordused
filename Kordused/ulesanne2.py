# Ülesanne 2: arvude summa vahemikus 0 kuni L
L = int(input("Sisesta arv L: "))

summa = 0
for arv in range(0, L + 1):
    summa = summa + arv

print("Arvude summa vahemikus 0 kuni", L, "on", summa)
