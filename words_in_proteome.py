from tkinter import *
from tkinter import messagebox



def read_words(filename):
    words = []
    fichier = open(filename, "r")
    for ligne in fichier:
        mot = ligne.replace("\n", "").upper()
        if len(mot) >= 3:
            words.append(mot)
    fichier.close()
    return words


def read_sequences(filename):
    sequences = {}
    code_prot = ""
    fichier = open(filename, "r")
    for ligne in fichier:
        ligne = ligne.replace("\n", "")
        if ligne.startswith(">"):
            morceaux = ligne.split("|")
            code_prot = morceaux[1]
            sequences[code_prot] = ""
        else:
            sequences[code_prot] = sequences[code_prot] + ligne
    fichier.close()
    return sequences



def search_words_in_proteome(words, sequences):
    nb_sequences = {}
    nb_occurrences = {}
    for mot in words:
        compteur_seq = 0
        compteur_occ = 0
        for code in sequences:
            if mot in sequences[code]:
                compteur_seq = compteur_seq + 1
                compteur_occ = compteur_occ + sequences[code].count(mot)
        if compteur_seq > 0:
            nb_sequences[mot] = compteur_seq
            nb_occurrences[mot] = compteur_occ
            print(mot, "found in", compteur_seq, "sequences")
    return [nb_sequences, nb_occurrences]



def find_most_frequent_word(resultats, unite="sequences"):
    meilleur_mot = ""
    maximum = 0
    for mot, nb in resultats.items():
        if nb > maximum:
            maximum = nb
            meilleur_mot = mot
    if unite == "sequences":
        print("=>", meilleur_mot, "found in", maximum, "sequences")
    else:
        print("=>", meilleur_mot, "found", maximum, "times")
    return meilleur_mot



def rechercher_un_mot():
    mot = E1.get().replace(" ", "").upper()
    if len(mot) < 3:
        msg = messagebox.showinfo("Attention", "Veuillez saisir un mot d'au moins 3 lettres.")
    else:
        nb_seq = 0
        nb_occ = 0
        for code in dico_proteines:
            if mot in dico_proteines[code]:
                nb_seq = nb_seq + 1
                nb_occ = nb_occ + dico_proteines[code].count(mot)
        if nb_seq > 0:
            pourc = nb_seq / len(dico_proteines) * 100
            message = "Mot recherché : " + mot + "\n" \
                + "Présent dans " + str(nb_seq) + " séquences (" + '%.2f' % pourc + " %)\n" \
                + "Nombre total d'occurrences : " + str(nb_occ)
            msg = messagebox.showinfo("Résultat de la recherche", message)
        else:
            message = "Le mot " + mot + " n'a pas été trouvé dans le protéome."
            msg = messagebox.showinfo("Résultat de la recherche", message)


def afficher_resultats():
    message = "Analyse effectuée sur " + str(len(liste_mots)) + " mots et " \
        + str(len(dico_proteines)) + " protéines.\n\n" \
        + "Mot présent dans le plus de séquences : " + mot_seq + "\n" \
        + "Nombre de séquences : " + str(max_seq) + " (" + '%.2f' % pourcentage + " %)\n\n" \
        + "Mot le plus fréquent (occurrences) : " + mot_occ + "\n" \
        + "Nombre total d'occurrences : " + str(max_occ)
    msg = messagebox.showinfo("Résultats de l'analyse", message)





liste_mots = read_words("english-common-words.txt")
print("Nombre de mots sélectionnés :", len(liste_mots))


dico_proteines = read_sequences("human-proteome.fasta")
print("Nombre de séquences lues :", len(dico_proteines))
print("Séquence de O95139 :", dico_proteines["O95139"])


resultats = search_words_in_proteome(liste_mots, dico_proteines)
dico_sequences = resultats[0]
dico_occurrences = resultats[1]


mot_seq = find_most_frequent_word(dico_sequences)
max_seq = dico_sequences[mot_seq]
pourcentage = max_seq / len(dico_proteines) * 100
print("Pourcentage des séquences qui contiennent", mot_seq, ":", '%.2f' % pourcentage, "%")


mot_occ = find_most_frequent_word(dico_occurrences, "occurrences")
max_occ = dico_occurrences[mot_occ]


main = Tk()
main.title("Mots anglais dans le protéome humain")


texte_info = "Protéome chargé : " + str(len(dico_proteines)) + " protéines | Dictionnaire : " \
    + str(len(liste_mots)) + " mots"
L0 = Label(main, text = texte_info, font = ("Arial", 10, "bold"))
L0.pack()


L1 = Label(main, text = "Entrez un mot anglais (min. 3 lettres) :")
L1.pack()
E1 = Entry(main, bd = 5, justify = CENTER)
E1.pack()

B1 = Button(main, text = "Rechercher ce mot", bg = "lightblue", command = rechercher_un_mot)
B1.pack()
B2 = Button(main, text = "Afficher les résultats de l'analyse", bg = "lightgreen", command = afficher_resultats)
B2.pack()

main.mainloop()