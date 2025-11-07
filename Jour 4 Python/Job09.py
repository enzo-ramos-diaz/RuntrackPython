def moyenne(note1, note2, note3):
    return (note1 + note2 + note3) / 3

n1 = float(input("Entrez la première note : "))
n2 = float(input("Entrez la deuxième note : "))
n3 = float(input("Entrez la troisième note : "))

moyenne_etudiant = moyenne(n1, n2, n3)

if 15 <= moyenne_etudiant <= 20:
    print("Très bon élève")
elif 11 <= moyenne_etudiant <= 14:
    print("Bon élève")
elif 8 <= moyenne_etudiant <= 10:
    print("Élève moyen")
else:
    print("Élève devant faire des efforts")