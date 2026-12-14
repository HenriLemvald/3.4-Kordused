# Ülesanne 5: arvu numbrite summa ja korrutis (325 -> 10 ja 30)
arv = int(input("Sisesta täisarv: "))

alles = abs(arv)   # miinusmärk ei ole number
summa = 0
korrutis = 1

if alles == 0:
    korrutis = 0

while alles > 0:
    number = alles % 10
    summa = summa + number
    korrutis = korrutis * number
    alles = alles // 10

print("Arvu", arv, "numbrite summa on", summa, "ja korrutis on", korrutis)
