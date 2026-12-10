# Exercice 02 : classer avec des conditions


def classer_temperature(temperature):
    if temperature < 0:
        return "gel"
    elif temperature < 15:
        return "froid"
    elif temperature < 25:
        return "doux"
    else:
        return "chaud"


def est_bissextile(annee):
    return (annee % 4 == 0 and annee % 100 != 0) or annee % 400 == 0


# Cas limites : 0 et 15 tombent dans la catégorie du dessus
for temperature in [-3, 0, 15, 31]:
    print(f"{temperature} °C : {classer_temperature(temperature)}")

for annee in [2024, 1900, 2000]:
    if est_bissextile(annee):
        print(f"{annee} : bissextile")
    else:
        print(f"{annee} : non bissextile")
