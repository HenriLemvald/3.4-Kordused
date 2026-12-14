# Ülesanne 1: n jänest kõrvuti
jane = [
    r"(\_/)",
    r"(o o)",
    r"/ | \*",
]

# Kõik read sama laiaks, et jänesed jääksid kohakuti
laius = 0
for rida in jane:
    if len(rida) > laius:
        laius = len(rida)

n = int(input("Mitu jänest kuvada (1–9)? "))
while n < 1 or n > 9:
    n = int(input("Arv peab olema vahemikus 1–9. Sisesta uuesti: "))

for rida in jane:
    for i in range(n):
        print(rida.ljust(laius) + " ", end="")
    print()
