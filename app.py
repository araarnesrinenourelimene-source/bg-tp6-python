
# Page 32 : Liste de dictionnaires
student = [
    {"matricule": 1000, "nom": "JOHN", "prenom": "DOE", "note": 14, "no": 5},
    {"matricule": 2000, "nom": "BOB", "prenom": "CARLTON", "note": 7, "no": 2},
    {"matricule": 3000, "nom": "RAYANE", "prenom": "SMITH", "note": 13, "no": 3}
]

# Page 35 : Conditions
# Page 40 : Fonctions
def B(note: float):
    return note >= 10


# Page 32 : Liste et dictionnaires
# Page 35 : Conditions
# Page 40 : Fonctions
def A(students: list):
    result = []

    for s in students:
        if B(s["note"]):
            result.append({
                "mat": s["matricule"],
                "result": "ADMIS"
            })
        else:
            result.append({
                "mat": s["matricule"],
                "result": "AJOURNE"
            })

    return result


# Page 40 : Fonctions
# Page 35 : Conditions
def C(students: list):
    for s in students:
        if B(s["note"]):
            print(s["matricule"], ": ADMIS")
        else:
            print(s["matricule"], ": AJOURNE")


# Page 33 : Import JSON
import json

print(json.dumps(A(student)))
C(student)
