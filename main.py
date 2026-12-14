taches = []


def ajouter_tache():
    titre = input("Titre de la tâche : ").strip()
    if titre == "":
        print("Le titre ne peut pas être vide.")
    else:
        taches.append(titre)
        print("Tâche ajoutée avec succès.")


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche pour le moment.")
    else:
        for i in range(len(taches)):
            print(f"{i + 1}. {taches[i]}")

def demander_numero():
    saisie = input("Numéro de la tâche : ").strip()
    if not saisie.isdigit():
        print("Veuillez entrer un numéro valide.")
        return None
    numero = int(saisie)
    if numero < 1 or numero > len(taches):
        print("Ce numéro n'existe pas.")
        return None
    return numero - 1


def modifier_tache():
    if len(taches) == 0:
        print("Aucune tâche à modifier.")
        return
    afficher_taches()
    indice = demander_numero()
    if indice is None:
        return
    nouveau_titre = input("Nouveau titre : ").strip()
    if nouveau_titre == "":
        print("Le titre ne peut pas être vide.")
    else:
        taches[indice] = nouveau_titre
        print("Tâche modifiée avec succès.")

def supprimer_tache():
    if len(taches) == 0:
        print("Aucune tâche à supprimer.")
        return
    afficher_taches()
    indice = demander_numero()
    if indice is None:
        return
    confirmation = input(f"Supprimer « {taches[indice]} » ? (o/n) : ").strip().lower()
    if confirmation == "o":
        taches.pop(indice)
        print("Tâche supprimée.")
    else:
        print("Suppression annulée.")


def rechercher_tache():
    mot = input("Mot-clé à rechercher : ").strip().lower()
    trouve = False
    for i in range(len(taches)):
        if mot in taches[i].lower():
            print(f"{i + 1}. {taches[i]}")
            trouve = True
    if not trouve:
        print("Aucune tâche trouvée.")


choix = ""
while choix != "0":
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter   2. Afficher   3. Rechercher   4. Modifier   5. Supprimer   0. Quitter")
    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_tache()
    elif choix == "2":
        afficher_taches()
    elif choix == "3":
        rechercher_tache()
    elif choix == "4":
        modifier_tache()
    elif choix == "5":
        supprimer_tache()
    elif choix == "0":
        print("Au revoir !")
    else:
        print("Choix invalide.")