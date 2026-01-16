# Virtual Event Planner – Simulation Project (Ocena 6)

## Opis problema
Planiranje događaja (npr. modna revija, baby shower, večernji party) zahteva koordinaciju više elemenata kao što su gosti, aktivnosti, prostorije i vreme.  
Cilj ovog projekta je implementacija **jednostavne sekvencijalne simulacije planiranja događaja** koja modeluje interakciju između navedenih entiteta i prati promene stanja sistema kroz iteracije.

Projekat se realizuje kao sekvencijalna simulacija, bez paralelizacije i bez eksperimenata skaliranja, u skladu sa pravilima za izradu projekta za maksimalnu ocenu 6.

---

## Ciljevi projekta
- Implementacija simulacije događaja kroz diskretne iteracije  
- Modelovanje osnovnih entiteta i njihove međusobne interakcije  
- Generisanje fajlova koji opisuju promene stanja sistema po iteracijama  
- Primena osnovnih koncepata simulacije obrađenih na vežbama  

---

## Tehnologije
- **Python 3.x**
- Standardne Python biblioteke  
- Operativni sistem: Linux  


---

## Model simulacije

### Entiteti

**Gosti**
- jedinstveni identifikator  
- lista preferiranih aktivnosti  

**Aktivnosti**
- naziv aktivnosti  
- maksimalan broj učesnika  

**Prostorije**
- naziv prostorije  
- kapacitet prostorije  

---

### Tok simulacije
- Simulacija se izvršava kroz **diskretne iteracije**
- Svaka iteracija predstavlja jedan vremenski korak događaja
- U svakoj iteraciji:
  - gosti se dodeljuju aktivnostima na osnovu svojih preferencija  
  - proverava se dostupnost prostora i kapacitet prostorija  
  - ažurira se trenutno stanje sistema  

---

## Implementacija

### Sekvencijalna verzija (Python)
- Simulacija se izvršava u jednoj niti  
- Entiteti su predstavljeni korišćenjem klasa ili odgovarajućih struktura podataka  
- U svakoj iteraciji:
  - ažurira se stanje gostiju i aktivnosti  
  - stanje sistema se snima u izlazni fajl  

---

## Izlazni podaci
Generiše se najmanje jedan izlazni fajl koji sadrži:
- broj gostiju po aktivnosti  
- popunjenost prostorija  
- stanje sistema po iteracijama  

### Primer formata izlaza
Iteration 1:
Activity A: 5 guests
Activity B: 3 guests

Iteration 2:
Activity A: 4 guests
Activity B: 4 guests

## Zaključak
Projekat predstavlja jednostavnu sekvencijalnu simulaciju planiranja događaja koja demonstrira razumevanje osnovnih koncepata simulacije i iterativnog ažuriranja stanja sistema
