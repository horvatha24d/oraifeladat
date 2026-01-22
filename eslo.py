import random
lista=[random.randint(0,9) for _ in range(10)]
print("Eredeti lista:", lista)


paratalanok = sum( x for x in lista if x %2 ==1)
print("Páratlanok összege:", paratalanok)

listae=list(set(lista))
print("Egyedi elemek listája:_", listae)

szerep=set(listae)
mindnesz=set(range(10))
hianyzósz=mindnesz-szerep

if hianyzósz:
    print("Hiányzó számok a listából:", hianyzósz)
else:   
    print("A lista tartalmazza az összes számot 0-tól 9-ig.")
