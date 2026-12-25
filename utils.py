import json

def chemin(nom):
    fichier="data/"
    fichier+=nom
    fichier+=".json"
    return fichier


def charger_fichier(nom):
    fichier = chemin(nom)
    f = open(fichier, "r",encoding="utf-8")
    contenu = json.load(f)
    f.close()
    return contenu

def ecrire_json(donnes,nom):
    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(donnes, f, ensure_ascii=False, indent=4)
def noter_au_journal(message):
    with open (chemin("journal_enquete.txt"),"a",encoding="utf-8") as f:
        f.write("message")
def remplacer_rapport(contenu):
    with open (chemin("rapport_final.txt"), "w", encoding="utf-8") as f:
        f.write(contenu)
def trier(scores):
    liste_scores = list(scores.items())
    for i in range(len(liste_scores)):
        for j in range(i+1,len(liste_scores)):
            if liste_scores[j][1]>liste_scores[i][1]:
                liste_scores[i],liste_scores[j]=liste_scores[j],liste_scores[i]
    return liste_scores
