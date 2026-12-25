import json

from utils import charger_fichier
from personnages import  VISITEURS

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
    elif role== "empreinte_gants" or role== "chronologie_trou":
        if verite["coupable_principal"]!= None:
            implique.append(verite["coupable_principal"])
    elif role=="extrait_camera":
        if verite["type_affaire"]!="mise_en_scene" and verite["coupable_principal"]!= None:
            implique.append(verite["coupable_principal"])
        else:
            if verite["innocente"]!= None:
                implique.append(verite["innocente"])
    elif role =="mise_en_scene":
        if verite["innocente"]!= None:
            implique.append(verite["innocente"])
    elif role== "alibi_solide":
        for visiteur in  VISITEURS:
            if visiteur[0]!=verite["coupable_principal"] and visiteur[0]!= verite["innocente"]:
                innocente.append(visiteur[0])
    elif role =="faux_vol":
        for visiteur in VISITEURS:
            innocente.append(visiteur[0])
    return implique , innocente


def cartes_trouvees(detective,verite):
    indices=charger_fichier("indices")
    cartes_indices_trouvees=[]
    for piste in indices:
        if piste["id"] in detective["indices_trouves"]:
            implique,innocente=_cibles(piste["role"],verite)
            piste ["implique"]=implique
            piste["innocente"]= innocente
            cartes_indices_trouvees.append(piste)
    return cartes_indices_trouvees

def analyser(detective,verite):
    scores =dict()
    score_suspicion=0
    carte_pour_scores=cartes_trouvees(detective,verite)
    for element_indice in carte_pour_scores:
        if element_indice["implique"]!=None:
            for element_implique in element_indice["implique"]:
def afficher_cartes(detective,verite):
def afficher_scores(scores):