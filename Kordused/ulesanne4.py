# Ülesanne 4: arvu ümberpööramine (3486 -> 6843)
arv = int(input("Sisesta naturaalarv: "))

alles = arv
tagurpidi = 0
while alles > 0:
    viimane = alles % 10            # võtame viimase numbri
    tagurpidi = tagurpidi * 10 + viimane
    alles = alles // 10             # eemaldame viimase numbri

print("Arv", arv, "ümberpööratult on", tagurpidi)
