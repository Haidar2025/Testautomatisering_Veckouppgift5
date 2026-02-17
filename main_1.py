# coding: utf-8
# ===================================
# Veckouppgift 5 - Sektion 1  
# Lasa och forsta kod - TDD-ovning
# ===================================

print("="*60)
print("SEKTION 1: Lasa och forsta kod - TDD")
print("="*60)

# ============================================================
# Uppgift 1: Ekvivalensklasser (Equivalence Classes)
# ============================================================
print("\n--- Uppgift 1: Ekvivalensklasser ---")
print("""
En ekvivalensklass ar en grupp av varden som testas pa samma satt.
Vi delar upp mojliga varden i klasser baserat pa hur funktionen beter sig.

1a. x > 100
    - Ekvivalensklass 1: x <= 100 (False)
    - Ekvivalensklass 2: x > 100 (True)
    Testdata: 50, 100, 101, 200

1b. y == 42
    - Ekvivalensklass 1: y != 42 (False)
    - Ekvivalensklass 2: y == 42 (True)
    Testdata: 0, 41, 42, 43, 100

1c. len(text) >= 5
    - Ekvivalensklass 1: len(text) < 5 (False)
    - Ekvivalensklass 2: len(text) >= 5 (True)
    Testdata: "", "abc", "abcd", "abcde", "abcdefgh"

1d. z == True
    - Ekvivalensklass 1: z != True (False)
    - Ekvivalensklass 2: z == True (True)
    Testdata: False, True, None, 0, 1

1e. 8 < v < 16
    - Ekvivalensklass 1: v <= 8 (False)
    - Ekvivalensklass 2: 8 < v < 16 (True)
    - Ekvivalensklass 3: v >= 16 (False)
    Testdata: 5, 8, 9, 12, 15, 16, 20

1f. w == 32 or w == 64 or w == 128
    - Ekvivalensklass 1: w inte 32, 64 eller 128 (False)
    - Ekvivalensklass 2: w == 32 (True)
    - Ekvivalensklass 3: w == 64 (True)
    - Ekvivalensklass 4: w == 128 (True)
    Testdata: 0, 16, 32, 48, 64, 96, 128, 256

1g. if x < 5: ... elif x < 10: ... elif x < 15: ... else ...
    - Ekvivalensklass 1: x < 5 (forsta if)
    - Ekvivalensklass 2: 5 <= x < 10 (forsta elif)
    - Ekvivalensklass 3: 10 <= x < 15 (andra elif)
    - Ekvivalensklass 4: x >= 15 (else)
    Testdata: 0, 3, 5, 7, 10, 12, 15, 20
""")

# ============================================================
# Uppgift 2: Testfall for sum_list
# ============================================================
print("\n--- Uppgift 2: Testfall for sum_list ---")

# Returnerar summan av alla tal i listan
def sum_list(lst):
    """Returnerar summan av alla tal i listan"""
    if not lst:  # Tom lista
        return 0
    return sum(lst)

# Testfall
def test_empty_list():
    """Test med en tom lista"""
    expected = 0
    actual = sum_list([])
    assert actual == expected
    print("[OK] test_empty_list: Passed!")

def test_number_list():
    """Test med listor av olika storlekar"""
    # Ett element
    assert sum_list([5]) == 5
    print("[OK] test_number_list (1 element): Passed!")
    
    # Tva element
    assert sum_list([3, 7]) == 10
    print("[OK] test_number_list (2 element): Passed!")
    
    # Fem element
    assert sum_list([1, 2, 3, 4, 5]) == 15
    print("[OK] test_number_list (5 element): Passed!")

# Kor tester
test_empty_list()
test_number_list()

# ============================================================
# Uppgift 3a: Diskutera count_vowels testfall
# ============================================================
print("\n--- Uppgift 3a: Diskutera count_vowels ---")
print("""
Funktionen ska rakna vokaler (aeiouyåäö) i ett ord.

Det givna testfallet testar endast ORD UTAN VOKALER.
For att testa funktionen ordentligt behover vi testa:

Tips 1: Kan funktionen hitta nagon vokal overhuvudtaget?
   Test: count_vowels("a") == 1

Tips 2: Kan den rakna alla vokaler?
   Test: count_vowels("aeiou") == 5

Tips 3: Kan den rakna samma vokal flera ganger?
   Test: count_vowels("aaa") == 3

Tips 4: Klarar den bade stora och sma bokstaver?
   Test: count_vowels("AEIOUaeiou") == 10

Tips 5: Klarar den svenska vokaler (åäö)?
   Test: count_vowels("åäö") == 3

Tips 6: Blandade ord med vokaler och konsonanter?
   Test: count_vowels("hello") == 2
   Test: count_vowels("Python") == 2
""")

# ============================================================
# Uppgift 3b: Implementera count_vowels med TDD
# ============================================================
print("\n--- Uppgift 3b: count_vowels Implementation (TDD) ---")

# Returnerar ett heltal med antalet vokaler som finns i ordet (aeiouyåäö)
def count_vowels(word):
    """Raknar antalet vokaler i ett ord (aeiouyåäö)"""
    vowels = "aeiouyåäö"
    count = 0
    
    for char in word.lower():  # Konvertera till sma bokstaver
        if char in vowels:
            count += 1
    
    return count

# TDD: Test forst (RED), sedan implementation (GREEN)
def test_no_vowels():
    """Test: Ord utan vokaler"""
    assert count_vowels("qwrt") == 0
    assert count_vowels("Tt") == 0
    assert count_vowels("123 123") == 0
    assert count_vowels("") == 0
    print("[OK] test_no_vowels: Passed!")

def test_single_vowel():
    """Test: En enda vokal"""
    assert count_vowels("a") == 1
    assert count_vowels("e") == 1
    assert count_vowels("å") == 1
    print("[OK] test_single_vowel: Passed!")

def test_all_vowels():
    """Test: Alla vokaler"""
    assert count_vowels("aeiouy") == 6
    assert count_vowels("åäö") == 3
    print("[OK] test_all_vowels: Passed!")

def test_repeated_vowels():
    """Test: Samma vokal flera ganger"""
    assert count_vowels("aaa") == 3
    assert count_vowels("eee") == 3
    print("[OK] test_repeated_vowels: Passed!")

def test_case_insensitive():
    """Test: Stora och sma bokstaver"""
    assert count_vowels("AEIOUaeiou") == 10
    assert count_vowels("ÅÄÖ") == 3
    print("[OK] test_case_insensitive: Passed!")

def test_mixed_words():
    """Test: Blandade ord"""
    assert count_vowels("hello") == 2
    assert count_vowels("Python") == 2
    assert count_vowels("Programming") == 3
    assert count_vowels("Testautomatisering") == 8  # e,a,u,o,a,i,e,i
    print("[OK] test_mixed_words: Passed!")

# Kor alla tester
test_no_vowels()
test_single_vowel()
test_all_vowels()
test_repeated_vowels()
test_case_insensitive()
test_mixed_words()

# ============================================================
# Uppgift 4: Testfall for find_max
# ============================================================
print("\n--- Uppgift 4: Testfall for find_max ---")

# Returnerar det storsta talet i listan
# Returnerar None om det inte finns nagot
def find_max(lst):
    """Hittar det storsta talet i en lista"""
    if not lst:
        return None
    return max(lst)

def test_find_max_empty():
    """Test: Tom lista"""
    assert find_max([]) is None
    print("[OK] test_find_max_empty: Passed!")

def test_find_max_single():
    """Test: Ett element"""
    assert find_max([42]) == 42
    print("[OK] test_find_max_single: Passed!")

def test_find_max_positive():
    """Test: Positiva tal"""
    assert find_max([1, 5, 3, 9, 2]) == 9
    assert find_max([10, 20, 15]) == 20
    print("[OK] test_find_max_positive: Passed!")

def test_find_max_negative():
    """Test: Negativa tal"""
    assert find_max([-5, -1, -10, -3]) == -1
    print("[OK] test_find_max_negative: Passed!")

def test_find_max_mixed():
    """Test: Blandade positiva och negativa"""
    assert find_max([-5, 10, -20, 15, 0]) == 15
    print("[OK] test_find_max_mixed: Passed!")

def test_find_max_duplicates():
    """Test: Flera varden samma som max"""
    assert find_max([5, 9, 9, 3, 9]) == 9
    print("[OK] test_find_max_duplicates: Passed!")

# Kor tester
test_find_max_empty()
test_find_max_single()
test_find_max_positive()
test_find_max_negative()
test_find_max_mixed()
test_find_max_duplicates()

# ============================================================
# Uppgift 5: Testfall for find_2nd_max
# ============================================================
print("\n--- Uppgift 5: Testfall for find_2nd_max ---")

# Returnerar det nast storsta talet i listan
# Returnerar None om det inte finns nagot
# Om det ar delad forstaplats sa returneras det talet
def find_2nd_max(lst):
    """Hittar det nast storsta talet i en lista"""
    if not lst or len(lst) < 2:
        return None
    
    # Ta bort dubbletter och sortera
    unique_sorted = sorted(set(lst), reverse=True)
    
    # Om alla tal ar samma
    if len(unique_sorted) == 1:
        return unique_sorted[0]  # Delad forstaplats
    
    return unique_sorted[1]  # Nast storsta

def test_find_2nd_max_empty():
    """Test: Tom lista"""
    assert find_2nd_max([]) is None
    print("[OK] test_find_2nd_max_empty: Passed!")

def test_find_2nd_max_single():
    """Test: Ett element - ingen andraplacering"""
    assert find_2nd_max([42]) is None
    print("[OK] test_find_2nd_max_single: Passed!")

def test_find_2nd_max_normal():
    """Test: Normal lista med olika varden"""
    assert find_2nd_max([1, 5, 3, 9, 2]) == 5
    assert find_2nd_max([10, 20, 15, 30]) == 20
    print("[OK] test_find_2nd_max_normal: Passed!")

def test_find_2nd_max_tied_first():
    """Test: Delad forstaplats - returnera det vardet"""
    assert find_2nd_max([9, 9, 9]) == 9
    assert find_2nd_max([10, 10, 5]) == 5  # Nast storsta ar 5
    print("[OK] test_find_2nd_max_tied_first: Passed!")

def test_find_2nd_max_duplicates():
    """Test: Dubbletter av andraplatsen"""
    assert find_2nd_max([5, 9, 5, 3, 9]) == 5
    print("[OK] test_find_2nd_max_duplicates: Passed!")

def test_find_2nd_max_negative():
    """Test: Negativa tal"""
    assert find_2nd_max([-5, -1, -10, -3]) == -3
    print("[OK] test_find_2nd_max_negative: Passed!")

def test_find_2nd_max_mixed():
    """Test: Blandade positiva och negativa"""
    assert find_2nd_max([-5, 10, -20, 15, 0]) == 10
    print("[OK] test_find_2nd_max_mixed: Passed!")

# Kor tester
test_find_2nd_max_empty()
test_find_2nd_max_single()
test_find_2nd_max_normal()
test_find_2nd_max_tied_first()
test_find_2nd_max_duplicates()
test_find_2nd_max_negative()
test_find_2nd_max_mixed()

print("\n" + "="*60)
print("Sektion 1 Komplett!")
print("   [OK] Ekvivalensklasser analyserade")
print("   [OK] sum_list testfall implementerade")
print("   [OK] count_vowels med TDD (RED->GREEN->REFACTOR)")
print("   [OK] find_max med omfattande testfall")
print("   [OK] find_2nd_max med edge cases")
print("="*60)
