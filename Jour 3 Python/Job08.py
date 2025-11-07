a = int(input("Longueur du côté a : "))
b = int(input("Longueur du côté b : "))
c = int(input("Longueur du côté c : "))

if a + b < c or a + c < b or b + c < a:
    print("Le triangle n'est pas possible")

elif a*a + b*b == c*c or a*a + c*c == b*b or b*b + c*c == a*a:
    print("Le triangle est rectangle")

elif a == b and b == c:
    print("Le triangle est équilatéral")

elif a == b or b == c or a == c:   
    print("Le triangle est isocèle")

else:
    print("Le triangle est quelconque")