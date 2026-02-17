# coding: utf-8
# ===================================
# Veckouppgift 5 - Sektion 4
# TDD - Multiplikationstabell
# ===================================

print("="*60)
print("SEKTION 4: TDD - Multiplikationstabell")
print("="*60)

# ============================================================
# Uppgift: multiplication_table
# ============================================================
print("\n--- multiplication_table: Generera multiplikationstabell ---")
print("""
Funktion som tar ett tal och returnerar en lista med 
multiplikationstabellen fran 1 till 10.

TDD-Process: RED -> GREEN -> REFACTOR

Acceptanskriterier (AK):
1. Tabellen innehåller 10 element
2. Första elementet är talet * 1
3. Sista elementet är talet * 10
4. Alla värden är korrekta multiplikationer
5. Fungerar med positiva tal
6. Fungerar med negativa tal
7. Fungerar med noll
""")

# ============================================================
# STEG 1: RED - Skriv testerna först
# ============================================================
print("\n[RED] Skriv testerna forst:")

def test_table_length():
    """AK 1: Tabellen innehaller 10 element"""
    result = multiplication_table(5)
    assert len(result) == 10
    print("  [OK] test_table_length")

def test_first_element():
    """AK 2: Forsta elementet ar talet * 1"""
    assert multiplication_table(5)[0] == 5
    assert multiplication_table(7)[0] == 7
    assert multiplication_table(12)[0] == 12
    print("  [OK] test_first_element")

def test_last_element():
    """AK 3: Sista elementet ar talet * 10"""
    assert multiplication_table(5)[-1] == 50
    assert multiplication_table(7)[-1] == 70
    assert multiplication_table(12)[-1] == 120
    print("  [OK] test_last_element")

def test_all_values():
    """AK 4: Alla varden ar korrekta multiplikationer"""
    result = multiplication_table(3)
    expected = [3, 6, 9, 12, 15, 18, 21, 24, 27, 30]
    assert result == expected
    print("  [OK] test_all_values")

def test_positive_numbers():
    """AK 5: Fungerar med positiva tal"""
    result = multiplication_table(8)
    expected = [8, 16, 24, 32, 40, 48, 56, 64, 72, 80]
    assert result == expected
    print("  [OK] test_positive_numbers")

def test_negative_numbers():
    """AK 6: Fungerar med negativa tal"""
    result = multiplication_table(-4)
    expected = [-4, -8, -12, -16, -20, -24, -28, -32, -36, -40]
    assert result == expected
    print("  [OK] test_negative_numbers")

def test_zero():
    """AK 7: Fungerar med noll"""
    result = multiplication_table(0)
    expected = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    assert result == expected
    print("  [OK] test_zero")

# ============================================================
# STEG 2: GREEN - Implementera funktionen (enklaste lösning)
# ============================================================
print("\n[GREEN] Implementera funktionen:")

def multiplication_table(n):
    """
    Genererar en multiplikationstabell for ett tal fran 1 till 10.
    
    Args:
        n: Talet att multiplicera
        
    Returns:
        Lista med [n*1, n*2, n*3, ..., n*10]
    """
    result = []
    for i in range(1, 11):
        result.append(n * i)
    return result

print("  Funktion implementerad: multiplication_table(n)")

# ============================================================
# STEG 3: RED - Kör testerna
# ============================================================
print("\n[RED] Kor testerna:")
test_table_length()
test_first_element()
test_last_element()
test_all_values()
test_positive_numbers()
test_negative_numbers()
test_zero()

# ============================================================
# STEG 4: REFACTOR - Förbättra koden
# ============================================================
print("\n[REFACTOR] Forbattra koden med list comprehension:")

def multiplication_table_refactored(n):
    """
    Genererar en multiplikationstabell for ett tal fran 1 till 10.
    Refactored version med list comprehension.
    """
    return [n * i for i in range(1, 11)]

print("  Refactored version: anvander list comprehension")

# Verifiera att refactorad version fungerar identiskt
def verify_refactor():
    """Verifierar att refactoring inte andrat funktionaliteten"""
    test_values = [5, 7, 12, 3, 8, -4, 0]
    
    for value in test_values:
        result_original = multiplication_table(value)
        result_refactored = multiplication_table_refactored(value)
        assert result_original == result_refactored
    
    print("  [OK] Refactoring verifierad - bada versionerna fungerar identiskt")

verify_refactor()

# ============================================================
# Demo: Visuell presentation av multiplikationstabellen
# ============================================================
print("\n" + "="*60)
print("DEMO: Visuell presentation av multiplikationstabellen")
print("="*60)

def display_table(n):
    """Visar multiplikationstabellen pa ett fint satt"""
    print(f"\nMultiplikationstabell for {n}:")
    print("-" * 30)
    table = multiplication_table_refactored(n)
    for i, value in enumerate(table, start=1):
        print(f"  {n} x {i:2d} = {value:4d}")
    print("-" * 30)

# Visa olika tabeller
display_table(5)
display_table(7)
display_table(12)
display_table(-3)

# ============================================================
# Extra: Generera full tabell 1-10
# ============================================================
print("\n" + "="*60)
print("BONUS: Full multiplikationstabell (1-10)")
print("="*60)

def full_multiplication_table():
    """Genererar och visar full tabell 1-10"""
    print("\n    ", end="")
    for i in range(1, 11):
        print(f"{i:4d}", end="")
    print("\n" + "=" * 50)
    
    for row in range(1, 11):
        print(f"{row:2d} |", end="")
        table = multiplication_table_refactored(row)
        for value in table:
            print(f"{value:4d}", end="")
        print()

full_multiplication_table()

print("\n" + "="*60)
print("Sektion 4 Komplett!")
print("   [OK] multiplication_table implementerad med TDD")
print("   [OK] Alla 7 acceptanskriterier testade")
print("   [OK] RED -> GREEN -> REFACTOR cykeln genomford")
print("   [OK] List comprehension anvand for elegant losning")
print("   [OK] Bonus: Visuell presentation av tabeller")
print("="*60)
