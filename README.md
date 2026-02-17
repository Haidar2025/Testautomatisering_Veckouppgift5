# Veckouppgift 5 - Test-Driven Development (TDD)

**Kurs:** Testautomatisering med Python  
**Student:** Haidar Alany
**Vecka:** 7 (9 februari 2026)  
**Tema:** TDD (Test-Driven Development), Ekvivalensklasser, Acceptanskriterier

---

## Innehallsforteckning

- [Oversikt](#oversikt)
- [Larismal](#larismal)
- [Projektstruktur](#projektstruktur)
- [Installation och Korning](#installation-och-korning)
- [Sektioner](#sektioner)
- [TDD-Metoden](#tdd-metoden)
- [Testresultat](#testresultat)
- [Reflektion](#reflektion)

---

## Oversikt

Denna veckouppgift fokuserar pa **Test-Driven Development (TDD)** - en utvecklingsmetodik dar man skriver tester **innan** man skriver koden. Uppgiften tacker:

- [OK] Ekvivalensklasser och testdata
- [OK] RED -> GREEN -> REFACTOR-cykeln
- [OK] Acceptanskriterier (AK)
- [OK] Omfattande testfall for olika scenarion
- [OK] Edge cases och gransfall

---


---

## Projektstruktur

```
Veckouppgift5/
│
├── main_1.py              # Section 1: Lasa och forsta kod
├── main_2.py              # Section 2: Ova pa TDD
├── main_3.py              # Section 3: Autocomplete List
├── main_4.py              # Section 4: Multiplikationstabell
├── main_5.py              # Section 5: Balansera listor
│
├── README.md              # Denna fil
├── .gitignore             # Git ignore-fil
│
└── 

---

## Installation och Korning

### Forutsattningar

- Python 3.x installerat
- Ingen externa bibliotek kravs (endast standard library)

### Kora programmen

```bash
# Section 1: Ekvivalensklasser och grundlaggande TDD
python main_1.py

# Section 2: TDD-ovningar (temperatur, ord, median, sortering)
python main_2.py

# Section 3: Autocomplete-funktion
python main_3.py

# Section 4: Multiplikationstabell
python main_4.py

# Section 5: Balansera listor
python main_5.py
```

---

## Sektioner

### Section 1: Lasa och forsta kod (main_1.py)

**Innehall:**
- [OK] **Exercise 1:** Ekvivalensklasser for olika uttryck
- [OK] **Exercise 2:** Testfall for `sum_list` funktion
- [OK] **Exercise 3a:** Diskutera testfall for `count_vowels`
- [OK] **Exercise 3b:** Implementera `count_vowels` med TDD
- [OK] **Exercise 4:** Testfall for `find_max`
- [OK] **Exercise 5:** Testfall for `find_2nd_max`

**Fokus:** Forsta ekvivalensklasser, identifiera edge cases, skriva omfattande tester

**Korexempel:**
```bash
python main_1.py
```

---

### Section 2: Ova pa TDD (main_2.py)

**Innehall:**

#### 1. Celsius till Fahrenheit (`c_to_f`)
- Omvandlar grader Celsius till Fahrenheit
- Hanterar absoluta nollpunkten (-273.15 C)
- Testfall for fryspunkt, kokpunkt, kroppstemperatur

#### 2. Rakna ord (`count_words`)
- Raknar antal ord i en mening
- Hanterar extra mellanslag
- TDD: AK1-AK5 implementerade

#### 3. Hitta median (`find_median`)
- Hittar medianen i en lista med tal
- Udda antal: mittersta talet
- Jamnt antal: medelvarde av tva mittersta
- Fungerar med osorterade listor

#### 4. Kontrollera sortering (`is_sorted_ascending`)
- Kontrollerar om lista ar sorterad i stigande ordning
- Hanterar tomma listor, dubbletter
- 7 omfattande acceptanskriterier

**Korexempel:**
```bash
python main_2.py
```

---

### Section 3: Autocomplete List (main_3.py)

**Funktionalitet:** Sokfunktion som filtrerar anvandare medan man skriver

**Acceptanskriterier:**
- AK1: Tom lista returnerar tom lista
- AK2: Tom prefix returnerar alla ord
- AK3: Ord som matchar prefix returneras
- AK4: Endast matchande ord returneras
- AK5: Skiftlageskansligt (case-sensitive)
- AK6: Prefix langre an ordet ger ingen match
- AK7: Behall ordning fran originallistan

**TDD-process:**
```
RED -> Skriv testfall som misslyckas
GREEN -> Implementera minimal kod for att passa testet
REFACTOR -> Forbattra koden utan att andra funktionalitet
```

**Interaktiv demo:** Ja [OK]

**Korexempel:**
```bash
python main_3.py
```

---

### Section 4: Multiplikationstabell (main_4.py)

**Funktionalitet:** Skapar multiplikationstabeller fran 1 till 10

**Exempel:**
```python
multiplication_table(3)   # -> [3, 6, 9, 12, 15, 18, 21, 24, 27, 30]
multiplication_table(7)   # -> [7, 14, 21, 28, 35, 42, 49, 56, 63, 70]
```

**Acceptanskriterier:**
- AK1: Tabellen innehaller 10 element
- AK2: Forsta elementet ar talet * 1
- AK3: Sista elementet ar talet * 10
- AK4: Alla varden ar korrekta multiplikationer
- AK5: Fungerar med positiva tal
- AK6: Fungerar med negativa tal
- AK7: Fungerar med noll

**Features:**
- [OK] List comprehension (pythonic)
- [OK] Interaktiv demo
- [OK] Visuell display av flera tabeller

**Korexempel:**
```bash
python main_4.py
```

---

### Section 5: Balansera listor (main_5.py)

**Funktionalitet:** Balanserar tva listor sa de har (nastan) lika manga element

**Exempel:**
```python
list1 = [1, 2, 3, 4, 5]
list2 = [6]
balance_lists(list1, list2)
# -> list1 = [1, 2, 3]
# -> list2 = [6, 5, 4]
```

**Acceptanskriterier:**
- AK1: Lika langa listor: ingen forandring
- AK2: En lista ar langre: flytta element tills balans
- AK3: Flyttade element tas fran slutet av langre listan
- AK4: Flyttade element laggs till i slutet av kortare listan
- AK5: Udda differens: kortare far ett extra element
- AK6: Tom lista hanteras korrekt
- AK7: Fungerar med olika datatyper
- AK8: Modifierar originallistorna (in-place)

**Features:**
- [OK] Visuell representation med staplar
- [OK] Fungerar med strangar, tal, blandade typer
- [OK] Interaktiv demo

**Korexempel:**
```bash
python main_5.py
```

---

## Testresultat

Alla tester kors automatiskt nar programmen startas.

### Section 1 - Teststatistik
```
[OK] test_empty_list: Passed!
[OK] test_number_list (1 element): Passed!
[OK] test_number_list (2 element): Passed!
[OK] test_number_list (5 element): Passed!
[OK] test_no_vowels: Passed!
[OK] test_single_vowel: Passed!
[OK] test_all_vowels: Passed!
[OK] test_repeated_vowels: Passed!
[OK] test_case_insensitive: Passed!
[OK] test_mixed_words: Passed!
[OK] test_find_max_empty: Passed!
[OK] test_find_max_single: Passed!
[OK] test_find_max_positive: Passed!
[OK] test_find_max_negative: Passed!
[OK] test_find_max_mixed: Passed!
[OK] test_find_max_duplicates: Passed!
[OK] test_find_2nd_max_empty: Passed!
[OK] test_find_2nd_max_single: Passed!
[OK] test_find_2nd_max_normal: Passed!
[OK] test_find_2nd_max_tied_first: Passed!
[OK] test_find_2nd_max_duplicates: Passed!
[OK] test_find_2nd_max_negative: Passed!
[OK] test_find_2nd_max_mixed: Passed!

Total: 23/23 tester godkanda [OK]
```

### Section 2 - Teststatistik
```
c_to_f:               6/6 tester [OK]
count_words:          5/5 tester [OK]
find_median:          6/6 tester [OK]
is_sorted_ascending:  7/7 tester [OK]

Total: 24/24 tester godkanda [OK]
```

### Section 3 - Teststatistik
```
AK1: Tom lista returnerar tom lista [OK]
AK2: Tom prefix returnerar alla ord [OK]
AK3: Ord som matchar prefix returneras [OK]
AK4: Endast matchande ord returneras [OK]
AK5: Skiftlageskansligt [OK]
AK6: Prefix langre an ord [OK]
AK7: Behall ordning [OK]

Total: 7/7 acceptanskriterier uppfyllda [OK]
```

### Section 4 - Teststatistik
```
AK1: Tabellen innehaller 10 element [OK]
AK2: Forsta elementet ar talet * 1 [OK]
AK3: Sista elementet ar talet * 10 [OK]
AK4: Alla varden korrekta [OK]
AK5: Positiva tal [OK]
AK6: Negativa tal [OK]
AK7: Noll [OK]

Total: 7/7 acceptanskriterier uppfyllda [OK]
```

### Section 5 - Teststatistik
```
AK1: Lika langa listor [OK]
AK2: En lista langre [OK]
AK3: Element fran slutet [OK]
AK4: Element till slutet [OK]
AK5: Udda differens [OK]
AK6: Tom lista [OK]
AK7: Olika datatyper [OK]
AK8: In-place modification [OK]

Omfattande testsvit: 8/8 tester [OK]
```


---

## Kontakt

**Student:** Haidar Alany
**GitHub:** [Haidar2025](https://github.com/Haidar2025)  
**Repository:** [Testautomatisering_Veckouppgift5](https://github.com/Haidar2025/Testautomatisering_Veckouppgift5)

---

## Licens

Detta projekt ar skapat for utbildningssyfte som del av kursen Testautomatisering med Python.

---

**Skapad:** 07 februari 2026  
**Senast uppdaterad:** 18 februari 2026  

