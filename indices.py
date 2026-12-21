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
    implique = []
    innocente=[]
    if role =="contournement_alarme" or role =="temoignage_contradictoire":
        if verite["complice"]!= None:
            implique.append(verite["complice"])
        else:
            if verite["coupable_principal"] != None:
                implique.append(verite["coupable_principal"])
    if role== "empreinte_gants" or role== "chronologie_trou":
        implique.append(verite["coupable_principal"])
    if role=="extrait_camera":
        if verite["type_affaire"]!="mise_en_scene":
            implique.append(verite["coupable_principal"])
        else:
            if verite["type_affaire"]=="mise_en_scene":
                implique.append(verite["innocente"])


def cartes_trouvees(detective,verite):
def analyser(detective,verite):
def afficher_cartes(detective,verite):
def afficher_scores(scores):