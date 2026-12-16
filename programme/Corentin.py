import time

def lire_personnages(nom_fichier):
    fichier = open(nom_fichier, "r")
    L=[]
    for ligne in fichier:
