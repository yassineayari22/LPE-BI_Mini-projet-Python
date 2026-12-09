from tkinter import *
from tkinter import messagebox


# --- Étape 1 : Des mots ---
def read_words(filename):
    words = []
    fichier = open(filename, "r")
    for ligne in fichier:
        mot = ligne.strip().upper()
        if len(mot) >= 3:
            words.append(mot)
    fichier.close()
    return words


# --- Étape 2 : Des protéines ---
def read_sequences(filename):
    sequences = {}
    code_prot = ""
    fichier = open(filename, "r")
    for ligne in fichier:
        ligne = ligne.strip()
        if ligne.startswith(">"):
            morceaux = ligne.split("|")
            code_prot = morceaux[1]
            sequences[code_prot] = ""
        else:
            sequences[code_prot] = sequences[code_prot] + ligne
    fichier.close()
    return sequences


# --- Étape 3 & 5 : Recherche et comptage complet avec .count() ---
def search_words_in_proteome(words, sequences):
    resultats = {}
    for mot in words:
        compteur = 0
        for code in sequences:
            if mot in sequences[code]:
                compteur = compteur + sequences[code].count(mot)
        if compteur > 0:
            resultats[mot] = compteur
            print(mot, "found", compteur, "times")
    return resultats


# --- Étape 4 : Le mot le plus fréquent ---
def find_most_frequent_word(resultats):
    meilleur_mot = ""
    max_occ = 0
    for mot, nb in resultats.items():
        if nb > max_occ:
            max_occ = nb
            meilleur_mot = mot
    print("=>", meilleur_mot, "found", max_occ, "times")
    return meilleur_mot, max_occ


# --- Fonctions appelées par les boutons de l'interface (Étape 6) ---
def rechercher_un_mot():
    mot = E1.get().strip().upper()
    if len(mot) < 3:
        messagebox.showinfo("Attention", "Veuillez saisir un mot d'au moins 3 lettres.")
    else:
        nb_sequences = 0
        nb_occurrences = 0
        for code in dico_proteines:
            if mot in dico_proteines[code]:
                nb_sequences = nb_sequences + 1
                nb_occurrences = nb_occurrences + dico_proteines[code].count(mot)

        if nb_occurrences > 0:
            pourcentage = round((nb_sequences / len(dico_proteines)) * 100, 2)
            message = (
                "Mot recherché : " + mot + "\n"
                + "Présent dans : " + str(nb_sequences) + " séquences (" + str(pourcentage) + " %)\n"
                + "Nombre total d'occurrences : " + str(nb_occurrences) + " fois"
            )
            messagebox.showinfo("Résultat de la recherche", message)
        else:
            messagebox.showinfo("Résultat de la recherche", "Le mot " + mot + " n'a pas été trouvé dans le protéome.")


def lancer_analyse_complete():
    dico_resultats = search_words_in_proteome(liste_mots, dico_proteines)
    mot_frequent, nb_occurrences = find_most_frequent_word(dico_resultats)
    message = (
        "Analyse terminée sur " + str(len(liste_mots)) + " mots et "
        + str(len(dico_proteines)) + " protéines.\n\n"
        + "Mot le plus fréquent : " + mot_frequent + "\n"
        + "Nombre total d'occurrences : " + str(nb_occurrences) + " times"
    )
    messagebox.showinfo("Mot le plus fréquent", message)


# --- Chargement des données ---
liste_mots = read_words("english-common-words.txt")
print("Nombre de mots sélectionnés :", len(liste_mots))

dico_proteines = read_sequences("human-proteome.fasta")
print("Nombre de séquences lues :", len(dico_proteines))
print("Séquence de O95139 :", dico_proteines["O95139"])


# --- Étape 6 : Création de l'interface graphique tkinter ---
main = Tk()
main.title("Mots anglais dans le protéome humain")

L_info = Label(
    main,
    text="Protéome chargé : " + str(len(dico_proteines)) + " protéines | Dictionnaire : " + str(len(liste_mots)) + " mots",
    font=("Arial", 10, "bold")
)
L_info.pack()

L1 = Label(main, text="Entrez un mot anglais (min. 3 lettres) :")
L1.pack()

E1 = Entry(main, bd=5, justify=CENTER)
E1.pack()

B1 = Button(main, text="Rechercher ce mot", bg="lightblue", command=rechercher_un_mot)
B1.pack()

B2 = Button(main, text="Trouver le mot le plus fréquent (analyse complète)", bg="lightgreen", command=lancer_analyse_complete)
B2.pack()

B_quitter = Button(main, text="Quitter", command=main.destroy)
B_quitter.pack()

main.mainloop()