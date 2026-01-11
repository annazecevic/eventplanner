# Virtual Event Planner – High-Performance Event Simulation in Python and Rust

## Opis problema
Planiranje događaja (npr. modna revija, baby shower, večernji party) zahteva koordinaciju više resursa: prostora, gostiju, aktivnosti, dekoracija i vremena.  
Cilj projekta je razviti **simulator i planer događaja** koji omogućava:
- optimizaciju rasporeda aktivnosti i prostora  
- interakciju između različitih entiteta (gosti, aktivnosti, prostorije)  
- praćenje i vizualizaciju stanja događaja u realnom vremenu  

Simulacija se izvršava iterativno i omogućava paralelnu obradu različitih aspekata događaja, što omogućava istraživanje skalabilnosti i performansi.



## Ciljevi projekta
- Razvoj **sekvencijalne i paralelne simulacije događaja**  
- Poređenje **Python i Rust implementacija**  
- Vizualizacija rasporeda i kretanja gostiju  
- Analiza performansi i potencijalnog ubrzanja paralelizacijom  
- Primena principa **agent-based modela** i mikroservisne arhitekture  



## Tehnologije
- **Python 3.x**  
  - `multiprocessing`  
  - `numpy` / standardne biblioteke  
- **Rust**  
  - `std::thread`  
  - `Arc`, `Mutex`  
- Vizualizacija: Rust (`plotters` ili slična biblioteka)  
- Operativni sistem: Linux  



## Model simulacije
- **Entiteti:**  
  - Gosti (svaki sa preferencijama i aktivnostima)  
  - Aktivnosti / radionice / performansi  
  - Prostorije / zone događaja  
- **Iteracije:**  
  - Svaka iteracija simulacije predstavlja jedan „korak“ u trajanju događaja  
  - Gosti se kreću između aktivnosti i prostorija prema rasporedu i preferencijama  
  - Sistem proverava dostupnost prostora i konfliktne situacije (preklapanje, gužve)  
- **Cilj simulacije:**  
  - Optimalan raspored aktivnosti  
  - Zadovoljstvo gostiju  
  - Ravnomerna raspodela u prostorijama  

## Implementacija

### Python implementacija

#### Sekvencijalna verzija
- Obrada svih entiteta u jednoj iteraciji  
- Ažuriranje stanja gostiju i aktivnosti  
- Snimanje rasporeda i pozicija po iteracijama  

#### Paralelna verzija
- Podela simulacije po prostorijama / zonama  
- Svaki proces obrađuje deo prostora i aktivnosti  
- Sinhronizacija entiteta na granicama zona  

### Rust implementacija

#### Sekvencijalna verzija
- Logički ekvivalentna Python verziji  
- Fokus na performanse i bezbedno upravljanje memorijom  

#### Paralelna verzija
- Paralelizacija korišćenjem niti (`std::thread`)  
- Deljenje podataka pomoću `Arc<Mutex<>>`  
- Paralelna obrada entiteta po prostorijama i aktivnostima  



## Eksperimenti performansi
- **Jako skaliranje:** konstantan broj aktivnosti i gostiju, varira broj procesorskih jezgara  
- **Slabo skaliranje:** broj gostiju i aktivnosti proporcionalno broju jezgara  
- Za svaku kombinaciju:
  - višestruka ponavljanja izvršavanja  
  - srednje vreme izvršavanja  
  - standardna devijacija  



## Vizualizacija
- 2D prikaz rasporeda događaja  
- Prikaz kretanja gostiju po prostorijama  
- Vizualizacija zauzetosti prostorija i aktivnosti  
- Vizualizacija generisana u Rust okruženju na osnovu fajlova sa iteracijama  



## Mikroservisna arhitektura (opciono)
- Servisi:  
  - Guest Management (informacije o gostima i preferencijama)  
  - Activity Scheduler (upravljanje aktivnostima i rasporedom)  
  - Venue Manager (prostorije i zauzetost)  
  - Analytics / Visualization (grafici i vizualizacija)  
- Komunikacija između servisa preko REST API-ja  
- Svaki servis može imati sopstvenu bazu podataka  



## Moguća proširenja
- Dinamičko prilagođavanje rasporeda u toku događaja  
- Dodavanje tipova gostiju sa različitim interesovanjima  
- Integracija sa kalendarima i notifikacijama  
- Generisanje izveštaja o zadovoljstvu i učinku događaja  



## Zaključak
Projekat objedinjuje **paralelno programiranje, agent-based modeliranje, mikroservisnu arhitekturu i vizualizaciju**, pružajući sveobuhvatnu primenu koncepata obrađenih na predmetu.


