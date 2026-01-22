szam=int(input("Kérek egy számot: "))
össz=0
szov=str(szam)
for karakter in szov:
    össz+=int(karakter)
print("A számjegyek összege:", össz)