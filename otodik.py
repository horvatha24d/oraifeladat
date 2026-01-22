szamok = []

while True:
    be = input("Adj meg egy számot (vagy írd be 'stop'-ot a befejezéshez): ")
    if be.lower() == "stop":
        break
    try:
        szam = float(be) 
        szamok.append(szam)
    except ValueError:
        print("Érvénytelen szám, próbáld újra!")

db = len(szamok)
print("Beolvasott számok darabszáma:", db)

if szamok: 
    kulonbseg = max(szamok) - min(szamok)
    print("A legnagyobb és legkisebb szám közötti különbség:", kulonbseg)

    oszthato_3 = [s for s in szamok if s % 3 == 0]
    print("A 3-al osztható számok:", oszthato_3)
else:
    print("Nem lett egy szám sem beolvasva.")
