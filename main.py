
import math
import pandas
import matplotlib.pyplot as plt

# Charger le dataset
data = pandas.read_csv("mots.csv")

mots = data["mot"].tolist()
categories = data["categorie"].tolist()

# Liste des catégories uniques
liste_categories = []

for categorie in categories:
    if categorie not in liste_categories:
        liste_categories.append(categorie)

print("Liste des catégories :")
print(liste_categories)

# Création des vecteurs
vecteurs = []

for categorie_mot in categories:

    vecteur = []

    for categorie in liste_categories:

        if categorie == categorie_mot:
            vecteur.append(1)
        else:
            vecteur.append(0)

    vecteurs.append(vecteur)

# Affichage
print("\nVecteurs des mots :\n")

for i in range(len(mots)):
    print(mots[i], "=", vecteurs[i])

    #calculs distance
    print("Distances : \n")
    for i in range(len(vecteurs)):
        for j in range(i+1, len(vecteurs)):
            somme = 0
            for k in range(len(liste_categories)):
                somme += (vecteurs[i][k]-vecteurs[j][k])**2
                distance = math.sqrt(somme)
                print(mots[i], "-", mots[j], "=", round(distance, 2))


                  #  6- Affichage graphique
plt.figure(figsize=(10,7))

for i in range(len(mots)):

    x = vecteurs[i][0]
    y = vecteurs[i][1]

    plt.scatter(x, y)
    plt.text(x + 0.02, y + 0.02, mots[i])

plt.title("Representation vectorielle des mots")
plt.xlabel("Dimension 1")
plt.ylabel("Dimension 2")
plt.grid()

plt.show()
