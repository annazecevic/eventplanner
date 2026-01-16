Virtual Event Planner – Simulation Project (Ocena 6)
Opis problema

Planiranje događaja (npr. modna revija, baby shower, večernji party) zahteva koordinaciju više elemenata: gostiju, aktivnosti, prostora i vremena.
Cilj ovog projekta je implementacija jednostavne simulacije planiranja događaja koja modeluje interakciju između navedenih entiteta i prati stanje sistema kroz iteracije.

Projekat se realizuje kao sekvencijalna simulacija, bez paralelizacije i bez eksperimenata skaliranja, u skladu sa pravilima za izradu projekta za maksimalnu ocenu 6.

Ciljevi projekta

Implementacija simulacije događaja kroz iteracije

Modelovanje osnovnih entiteta i njihove međusobne interakcije

Generisanje fajlova koji opisuju promene stanja sistema po iteracijama

Primeniti osnovne koncepte simulacije obrađene na vežbama

Tehnologije

Python 3.x

Standardne Python biblioteke

Operativni sistem: Linux

(Napomena: Projekat se realizuje isključivo u Python-u, bez paralelne implementacije i bez Rust-a, u skladu sa pravilima za ocenu 6.)

Model simulacije
Entiteti

Gosti

jedinstveni identifikator

lista preferiranih aktivnosti

Aktivnosti

naziv

maksimalan broj učesnika

Prostorije

naziv

kapacitet

Tok simulacije

Simulacija se izvršava kroz diskretne iteracije

Svaka iteracija predstavlja jedan vremenski korak događaja

U svakoj iteraciji:

gosti se dodeljuju aktivnostima prema preferencijama

proverava se dostupnost prostora i kapacitet

ažurira se stanje sistema

Implementacija
Sekvencijalna verzija (Python)

Simulacija se izvršava u jednoj niti

Entiteti su predstavljeni korišćenjem klasa ili struktura podataka

U svakoj iteraciji:

ažurira se stanje gostiju i aktivnosti

stanje sistema se snima u fajl

Izlazni podaci

Generiše se najmanje jedan fajl koji sadrži:

broj gostiju po aktivnosti

popunjenost prostorija

stanje sistema po iteracijama

Primer formata izlaza:

Iteration 1:
Activity A: 5 guests
Activity B: 3 guests

Iteration 2:
Activity A: 4 guests
Activity B: 4 guests


Zaključak

Projekat predstavlja jednostavnu sekvencijalnu simulaciju planiranja događaja koja demonstrira razumevanje osnovnih koncepata simulacije i iterativnog ažuriranja stanja sistema
