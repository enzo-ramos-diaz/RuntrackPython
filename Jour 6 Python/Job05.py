L = list(range(1,6))

def job05():
    print(L)
    print(L[1])
    L[3] = L[2] + L[4]
    print(L)
    print(L[-1])

job05()
