import time

from utils import *


def lire_personnages(nom_fichier):
    donnees = charger_fichier(nom_fichier)
    resultat = ()
    for personnage in donnees:
        identifiant = personnage["identifiant"]
        nom = personnage["nom"]
        fonction = personnage["fonction"]
        resultat = resultat + ((identifiant, nom, fonction),)
    return resultat


VISITEURS = lire_personnages("visiteurs")
EMPLOYES = lire_personnages("employes")

CODES = {}
for personnage in VISITEURS + EMPLOYES:
    code, nom, _ = personnage
    CODES[code] = nom