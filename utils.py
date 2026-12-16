import json

def chemin(nom):
    fichier="data/"
    fichier+=nom
    fichier+=".json"
    return fichier


def charger_fichier(nom):
    fichier = chemin(nom)
    f = open(fichier, "r")
    contenu = json.load(f)
    f.close()
    return contenu
#pull#