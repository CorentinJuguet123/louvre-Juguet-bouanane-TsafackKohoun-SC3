from utils import charger_fichier
def lire_pesonnage(nom_fichier):
    donnees=charger_fichier(nom_fichier)
    liste_tuples=list()
    for p in donnees:
        liste_tuples.append((p["code"],p["nom"],p["role"]))
    resultat=tuple(liste_tuples)
    return resultat

VISITEURS = lire_personnages("visiteurs")
EMPLOYES = lire_personnages("employes")

CODES = {}
for personnage in VISITEURS + EMPLOYES:
    code, nom, _ = personnage
    CODES[code] = nom