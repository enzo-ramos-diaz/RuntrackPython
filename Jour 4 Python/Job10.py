def pair_ou_impair():
    reponse = input("Entrez un nombre entier positif : ").strip().replace(',', '.')

    try:
        val = float(reponse)
    except ValueError:
        print("Erreur : entrez un nombre valide (ex : 4)")
        return

    if val != int(val):
        print("Erreur : entrez un entier (pas un nombre décimal)")
        return

    nombre = int(val)

    if nombre < 0:
        print("Erreur : entrez un entier positif")
    elif nombre % 2 == 0:
        print("pair")
    else:
        print("impair")


pair_ou_impair()
