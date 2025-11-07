x = int(input( 'Entrez un un numéro:' ))

for i in range(1,x+1):
    print(f"Table de {i}:")
    for j in range(1,11):
        print(i, "x" ,j, "=", i*j) 
print()
