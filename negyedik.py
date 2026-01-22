mond=input("Kérek egy mondatot: ")
if mond.endswith('.'):
    print("Ez a mondat kijelentő mondat.")
elif mond.endswith('?'):
    print("Ez a mondat kérdő mondat.")  
elif mond.endswith('!'):
    print("Ez a mondat felkiáltó/óhjató,vagy egyéb.")
else:
    print("Ennek a mondatnak nincsen a végen írásjel.")