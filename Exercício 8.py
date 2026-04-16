voto1 = 0
voto2 = 0
voto3 = 0
nulos = 0

while True:
    voto = int(input("Digite seu voto (1, 2, 3 ou 0 para sair): "))

    if voto == 0:
        break
    elif voto == 1:
        voto1 += 1
    elif voto == 2:
        voto2 += 1
    elif voto == 3:
        voto3 += 1
    else:
        nulos += 1

total = voto1 + voto2 + voto3 + nulos

if total > 0:
    p1 = (voto1 / total) * 100
    p2 = (voto2 / total) * 100
    p3 = (voto3 / total) * 100
    pn = (nulos / total) * 100
else:
    p1 = p2 = p3 = pn = 0

print("\nResultado da eleição:")
print(f"Candidato 1: {voto1} votos ({p1:.2f}%)")
print(f"Candidato 2: {voto2} votos ({p2:.2f}%)")
print(f"Candidato 3: {voto3} votos ({p3:.2f}%)")
print(f"Nulos: {nulos} votos ({pn:.2f}%)")

if voto1 > voto2 and voto1 > voto3:
    print("Vencedor: Candidato 1")
elif voto2 > voto1 and voto2 > voto3:
    print("Vencedor: Candidato 2")
elif voto3 > voto1 and voto3 > voto2:
    print("Vencedor: Candidato 3")
else:
    print("Empate!")