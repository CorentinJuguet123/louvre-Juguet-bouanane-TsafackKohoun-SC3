import time

def titre():
    print("----------------------------------------------------------------")
    print("Bonjour, je suis l'inspecteur Loïc. J'imagine que vous êtes le détective")
    time.sleep(2)
    print("Le vol s'est produit durant la nuit et nous avons besoin de vous.")
    time.sleep(2)
    print("Pour commencer, comment doit-on vous appeler ?")
    nom = input("Entrez votre nom : ")
    return nom

def main():
    nom_saisie = titre()
    detective = {
        "nom" : nom_saisie,
        "chapitre": 1,
        "score": 0,
        "suspects_identifies":[],
        "indicies_trouves":[]}
    print("Ok c'est nôté, maintenant passons à l'enquête, ca ne va pas attendre.")
