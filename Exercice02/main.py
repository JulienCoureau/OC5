students = {
    'Alice': {
         'Mathematiques': 90,
         'Francais': 80,
         'Histoire': 95
    },
    'Bob': {
         'Mathematiques': 75,
         'Francais': 85,
         'Histoire': 70
    },
     'Charlie': {
         'Mathematiques': 88,
         'Francais': 92,
         'Histoire': 78
     }
}
# Demande le nom de l'étudiant
nom = input("Entrez le nom de l'étudiant : ")

# Vérifie si l'étudiant existe
if nom in students:
    # Afficher les notes
    print(f"Notes de {nom} :")
    for matiere, note in students[nom].items():
        print(f"{matiere} : {note}")
    
    # Calcule la moyenne
    notes = students[nom].values()
    moyenne = sum(notes) / len(notes)
    print(f"Moyenne de {nom} : {moyenne}")
else:
    # Afficher le message d'erreur
    print(f"L'étudiant {nom} n'existe pas dans la liste.")