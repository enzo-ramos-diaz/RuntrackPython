nom_produit = "jeans"
prix_unitaire = 40.0
quantite = 5

print("stock actuel", quantite, nom_produit + " pour un prix unitaire de", prix_unitaire, "euros")
time.sleep(2)
print("produits a ajouter au stock:")
maj_stock = input()
derniere_quantite = input ("produits en stock" + str(quantite + int(maj_stock)))
quantite += int(maj_stock)
