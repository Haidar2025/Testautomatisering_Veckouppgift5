# coding: utf-8
# ===================================
# Veckouppgift 5 - Sektion 2
# Ova pa TDD
# ===================================

print("="*60)
print("SEKTION 2: Ova pa TDD")
print("="*60)

# ============================================================
# Uppgift 1: c_to_f - Celsius till Fahrenheit
# ============================================================
print("\n--- Uppgift 1: c_to_f (Celsius till Fahrenheit) ---")

def c_to_f(celsius):
    """
    Konverterar Celsius till Fahrenheit
    Formel: F = C * 9/5 + 32
    """
    return celsius * 9/5 + 32

# Testfall
def test_c_to_f_zero():
    """Test: 0 Celsius = 32 Fahrenheit"""
    assert c_to_f(0) == 32
    print("[OK] test_c_to_f_zero: Passed!")

def test_c_to_f_boiling():
    """Test: 100 Celsius = 212 Fahrenheit (kokpunkt)"""
    assert c_to_f(100) == 212
    print("[OK] test_c_to_f_boiling: Passed!")

def test_c_to_f_negative():
    """Test: Negativa temperaturer"""
    assert c_to_f(-40) == -40  # Samma varde!
    print("[OK] test_c_to_f_negative: Passed!")

def test_c_to_f_room_temp():
    """Test: Rumstemperatur"""
    result = c_to_f(20)
    assert abs(result - 68) < 0.01
    print("[OK] test_c_to_f_room_temp: Passed!")

def test_c_to_f_body_temp():
    """Test: Kroppstemperatur"""
    result = c_to_f(37)
    assert abs(result - 98.6) < 0.01
    print("[OK] test_c_to_f_body_temp: Passed!")

def test_c_to_f_decimals():
    """Test: Decimaltal"""
    result = c_to_f(25.5)
    assert abs(result - 77.9) < 0.01
    print("[OK] test_c_to_f_decimals: Passed!")

# Kor tester
test_c_to_f_zero()
test_c_to_f_boiling()
test_c_to_f_negative()
test_c_to_f_room_temp()
test_c_to_f_body_temp()
test_c_to_f_decimals()

# ============================================================
# Uppgift 2: count_words - Rakna ord
# ============================================================
print("\n--- Uppgift 2: count_words (Rakna ord) ---")
print("""
Acceptanskriterier (AK):
1. En tom strang returnerar 0
2. En strang med ett ord returnerar 1
3. En strang med flera ord returnerar korrekt antal
4. Extra mellanslag ignoreras
5. Tab och newline raknas som ordavskiljare
""")

# RED: Skriver testerna forst
def test_count_words_empty():
    """AK 1: Tom strang"""
    assert count_words("") == 0
    print("[OK] test_count_words_empty: Passed!")

def test_count_words_single():
    """AK 2: Ett ord"""
    assert count_words("Hello") == 1
    print("[OK] test_count_words_single: Passed!")

def test_count_words_multiple():
    """AK 3: Flera ord"""
    assert count_words("Hello world") == 2
    assert count_words("Python ar bast") == 3
    print("[OK] test_count_words_multiple: Passed!")

def test_count_words_extra_spaces():
    """AK 4: Extra mellanslag"""
    assert count_words("  Hello   world  ") == 2
    print("[OK] test_count_words_extra_spaces: Passed!")

def test_count_words_whitespace():
    """AK 5: Tab och newline"""
    assert count_words("Hello\tworld") == 2
    assert count_words("Hello\nworld") == 2
    assert count_words("Hello\t\n  world  \t") == 2
    print("[OK] test_count_words_whitespace: Passed!")

# GREEN: Implementera funktionen
def count_words(text):
    """Raknar antalet ord i en strang"""
    if not text or text.isspace():
        return 0
    return len(text.split())

# REFACTOR: Testa implementationen
test_count_words_empty()
test_count_words_single()
test_count_words_multiple()
test_count_words_extra_spaces()
test_count_words_whitespace()

# ============================================================
# Uppgift 3: find_median - Hitta median
# ============================================================
print("\n--- Uppgift 3: find_median (Hitta median) ---")
print("""
Median: Mittvarde i en sorterad lista
- Om udda antal: Mittvarde
- Om jamnt antal: Medelvarde av de tva mittersta
""")

# RED: Skriver testerna forst
def test_find_median_odd():
    """Test: Udda antal element"""
    assert find_median([1, 3, 5]) == 3
    assert find_median([1, 2, 3, 4, 5]) == 3
    print("[OK] test_find_median_odd: Passed!")

def test_find_median_even():
    """Test: Jamnt antal element"""
    assert find_median([1, 2, 3, 4]) == 2.5
    assert find_median([1, 5]) == 3.0
    print("[OK] test_find_median_even: Passed!")

def test_find_median_single():
    """Test: Ett element"""
    assert find_median([42]) == 42
    print("[OK] test_find_median_single: Passed!")

def test_find_median_unsorted():
    """Test: Osorterad lista"""
    assert find_median([5, 1, 3]) == 3
    assert find_median([10, 2, 8, 4]) == 6.0
    print("[OK] test_find_median_unsorted: Passed!")

def test_find_median_negative():
    """Test: Negativa tal"""
    assert find_median([-5, -1, -3]) == -3
    print("[OK] test_find_median_negative: Passed!")

def test_find_median_duplicates():
    """Test: Dubbletter"""
    assert find_median([5, 5, 5]) == 5
    assert find_median([1, 2, 2, 3]) == 2.0
    print("[OK] test_find_median_duplicates: Passed!")

# GREEN: Implementera funktionen
def find_median(lst):
    """Hittar medianen i en lista"""
    sorted_lst = sorted(lst)
    n = len(sorted_lst)
    mid = n // 2
    
    if n % 2 == 1:  # Udda antal
        return sorted_lst[mid]
    else:  # Jamnt antal
        return (sorted_lst[mid - 1] + sorted_lst[mid]) / 2

# REFACTOR: Testa implementationen
test_find_median_odd()
test_find_median_even()
test_find_median_single()
test_find_median_unsorted()
test_find_median_negative()
test_find_median_duplicates()

# ============================================================
# Uppgift 4: is_sorted_ascending - Ar listan sorterad?
# ============================================================
print("\n--- Uppgift 4: is_sorted_ascending (Ar listan sorterad?) ---")
print("""
Acceptanskriterier (AK):
1. Tom lista returnerar True
2. Lista med ett element returnerar True
3. Sorterad lista returnerar True
4. Osorterad lista returnerar False
5. Lista med samma element returnerar True
6. Lista med dubletter men sorterad returnerar True
7. Nedatgaende lista returnerar False
""")

# RED: Skriver testerna forst
def test_is_sorted_empty():
    """AK 1: Tom lista"""
    assert is_sorted_ascending([]) == True
    print("[OK] test_is_sorted_empty: Passed!")

def test_is_sorted_single():
    """AK 2: Ett element"""
    assert is_sorted_ascending([42]) == True
    print("[OK] test_is_sorted_single: Passed!")

def test_is_sorted_ascending_list():
    """AK 3: Sorterad lista"""
    assert is_sorted_ascending([1, 2, 3, 4, 5]) == True
    assert is_sorted_ascending([1, 3, 5, 7]) == True
    print("[OK] test_is_sorted_ascending_list: Passed!")

def test_is_sorted_unsorted():
    """AK 4: Osorterad lista"""
    assert is_sorted_ascending([1, 3, 2, 4]) == False
    assert is_sorted_ascending([5, 1, 3]) == False
    print("[OK] test_is_sorted_unsorted: Passed!")

def test_is_sorted_all_same():
    """AK 5: Samma element"""
    assert is_sorted_ascending([5, 5, 5, 5]) == True
    print("[OK] test_is_sorted_all_same: Passed!")

def test_is_sorted_duplicates():
    """AK 6: Dubbletter men sorterad"""
    assert is_sorted_ascending([1, 2, 2, 3, 4]) == True
    assert is_sorted_ascending([1, 1, 2, 3, 3, 5]) == True
    print("[OK] test_is_sorted_duplicates: Passed!")

def test_is_sorted_descending():
    """AK 7: Nedatgaende lista"""
    assert is_sorted_ascending([5, 4, 3, 2, 1]) == False
    print("[OK] test_is_sorted_descending: Passed!")

# GREEN: Implementera funktionen
def is_sorted_ascending(lst):
    """Kontrollerar om listan ar sorterad i stigande ordning"""
    if len(lst) <= 1:
        return True
    
    for i in range(len(lst) - 1):
        if lst[i] > lst[i + 1]:
            return False
    
    return True

# REFACTOR: Testa implementationen
test_is_sorted_empty()
test_is_sorted_single()
test_is_sorted_ascending_list()
test_is_sorted_unsorted()
test_is_sorted_all_same()
test_is_sorted_duplicates()
test_is_sorted_descending()

print("\n" + "="*60)
print("Sektion 2 Komplett!")
print("   [OK] c_to_f - Temperaturkonvertering (6 tester)")
print("   [OK] count_words - Ordrakning med AK (5 tester)")
print("   [OK] find_median - Median med edge cases (6 tester)")
print("   [OK] is_sorted_ascending - Sorteringskontroll (7 AK)")
print("="*60)
