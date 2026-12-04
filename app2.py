
# Page 32 : Liste de dictionnaires
C = [
    {"nom": "compte1", "solde": 3000},
    {"nom": "compte2", "solde": 500},
    {"nom": "compte3", "solde": 1500},
    {"nom": "compte4", "solde": 800}
]

# Page 40 : Fonctions
# Page 35 : Conditions
def deposer(c: dict, somme: float):
    if somme > 0:
        c["solde"] += somme
        return {"compte": c["nom"], "solde": c["solde"]}
    else:
        return {"erreur": "Montant invalide"}


# Page 40 : Fonctions
# Page 35 : Conditions
def retirer(c: dict, somme: float):
    if somme > 0 and somme <= c["solde"]:
        c["solde"] -= somme
        return {"compte": c["nom"], "solde": c["solde"]}
    else:
        return {"erreur": "Montant invalide ou solde insuffisant"}


# Page 40 : Fonctions
def afficher(c: list):
    total = 0

    for compte in c:
        total += compte["solde"]

    print("Total :", total)

    return {"total": total}


# Page 40 : Fonctions
# Page 35 : Conditions
def filtre1000(c: list):
    result = []

    for compte in c:
        if compte["solde"] >= 1000:
            result.append({
                "compte": compte["nom"],
                "solde": compte["solde"]
            })

    return result


# Tri des comptes par solde décroissant
def trier(c: list):
    result = sorted(c, key=lambda compte: compte["solde"], reverse=True)

    liste = []

    for compte in result:
        liste.append({
            "compte": compte["nom"],
            "solde": compte["solde"]
        })

    return liste


# Page 33 : Import JSON
import json

print(json.dumps(deposer(C[0], 500)))
print(json.dumps(retirer(C[1], 200)))
print(json.dumps(afficher(C)))
print(json.dumps(filtre1000(C)))
print(json.dumps(trier(C)))
