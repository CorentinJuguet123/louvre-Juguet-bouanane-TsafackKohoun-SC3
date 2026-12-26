"""import indices
detective = {"indices_trouves": ["I01", "I02"]}
verite = {"coupable_principal": "V04", "complice": "E02", "innocente": None, "type_affaire": "voleur_complice"}
print(indices.cartes_trouvees(detective, verite)) # je teste le code ici . vous pouvez l'effacer"""


"""from indices import analyser

detective = {"indices_trouves": ["I01", "I02"]}
verite = {
    "coupable_principal": "V04",
    "complice": "E02",
    "innocente": None,
    "type_affaire": "voleur_complice",
    "scores_de_base": {"V01": 5, "V04": 12, "E02": 23}
}

print(analyser(detective, verite))
print(detective["hypotheses"])"""

from indices import afficher_scores

afficher_scores({"V01": 5, "V04": 27, "E02": 38})