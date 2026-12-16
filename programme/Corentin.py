import time
import json

def charger_fichier(nom):
    fichier = chemin(nom)
    f = open(fichier, "r")
    contenu = json.load(f)
    f.close()
    return contenu