import json

def choisir_indices(type_affaire):
    with open("indices.json", "r", encoding="utf-8") as fichier:
        donnees = json.load(fichier)

    indices = []

    for indice in donnees:
        if type_affaire == "faux_vol":
            if indice["id"] in ["I01", "I07", "I09", "I10"]:
                indices.append(indice["id"])

        elif type_affaire == "mise_en_scene":
            if indice["id"] in ["I01", "I02", "I03", "I04", "I05", "I06", "I07", "I08"]:
                indices.append(indice["id"])

        else:
            if indice["id"] in ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]:
                indices.append(indice["id"])

    return indices

def _cibles(role,verite):
def cartes_trouvees(detective,verite):
def analyser(detective,verite):
def afficher_cartes(detective,verite):
def afficher_scores(scores):