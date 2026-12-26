import json
from utils import charger_fichier,trier
from personnages import  VISITEURS,CODES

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
    scores =dict(verite["scores_de_base"])
    carte_pour_scores=cartes_trouvees(detective,verite)
    for element_cartes_scores in carte_pour_scores:
        for element_implique in element_cartes_scores["implique"]:
            scores[element_implique]+=15
        for element_innocente in element_cartes_scores["innocente"]:
            scores[element_innocente]-= 20
    for element in scores:
        if scores[element] < 0:
            scores[element] = 0
        if scores[element] >100:
            scores[element] = 100
    liste_message =[]
    for code , code_scores in scores.items():
        if code_scores >= 70:
            message= CODES[code]+ " très suspect & il faut concentrer ses recherches sur lui"
            liste_message.append(message)
        elif 45<= code_scores < 70:
            message = CODES[code]+ " suspect & doit être  interrogé en priorité "
            liste_message.append(message)
        elif code_scores <=10:
            message = CODES[code] + " le personnage est quasiment innocenté "
            liste_message.append(message)
    detective["hypotheses"]= liste_message
    return scores
def afficher_cartes(detective,verite):
    for element in cartes_trouvees(detective,verite):
        print("◈",element["titre"])
        print(element["texte"])
def afficher_scores(scores):
    print("---------------------Score de suspicion sur 100----------------")
    for code, score in trier(scores):
        print(CODES[code],":",score)


    """detective = {
        "nom": "Warne",
        "chapitre": 4,
        "score": 25,
        "suspects_identifies": ["V01", "V03", "V05"],
        "indices_trouves": ["I01", "I03", "I04", "I05"]
    }

    verite = {
        "coupable_principal": "V04",
        "complice": "E02",
        "type_affaire": "voleur_complice",
        "innocente": None,
        "vol_au_depart": 20600000,
        "scores_de_base": {"V01": 18, "V02": 7, "V03": 25, "V04": 12,
                           "V05": 21, "V06": 9, "V07": 28, "E01": 15,
                           "E02": 23, "E03": 8, "E04": 19, "E05": 11
                           }}"""