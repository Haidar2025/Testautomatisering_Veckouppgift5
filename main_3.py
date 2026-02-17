# coding: utf-8
# ===================================
# Veckouppgift 5 - Sektion 3
# TDD - Autocomplete
# ===================================

print("="*60)
print("SEKTION 3: TDD - Autocomplete")
print("="*60)

# ============================================================
# Uppgift: autocomplete_list
# ============================================================
print("\n--- autocomplete_list: Autocomplete funktion ---")
print("""
Funktion som tar emot en lista och ett prefix och returnerar 
alla strängar som börjar med prefixet.

TDD-Process: RED -> GREEN -> REFACTOR

Acceptanskriterier (AK):
1. Tom lista returnerar tom lista
2. Tom prefix-sträng returnerar alla ord
3. Ord som matchar prefix returneras
4. Endast matchande ord returneras
5. Skiftlägeskänsligt (case-sensitive)
6. Prefix längre än ordet ger ingen match
7. Behåll ordning från originallistan
""")

# ============================================================
# STEG 1: RED - Skriv testerna först
# ============================================================
print("\n[RED] Skriv testerna först:")

def test_autocomplete_empty_list():
    """AK 1: Tom lista returnerar tom lista"""
    result = autocomplete_list([], "a")
    assert result == []
    print("  [OK] test_autocomplete_empty_list")

def test_autocomplete_empty_prefix():
    """AK 2: Tom prefix returnerar alla ord"""
    words = ["apple", "banana", "cherry"]
    result = autocomplete_list(words, "")
    assert result == ["apple", "banana", "cherry"]
    print("  [OK] test_autocomplete_empty_prefix")

def test_autocomplete_matching_words():
    """AK 3: Ord som matchar prefix returneras"""
    words = ["apple", "apricot", "banana"]
    result = autocomplete_list(words, "ap")
    assert result == ["apple", "apricot"]
    print("  [OK] test_autocomplete_matching_words")

def test_autocomplete_only_matching():
    """AK 4: Endast matchande ord returneras"""
    words = ["apple", "banana", "apricot", "cherry", "avocado"]
    result = autocomplete_list(words, "a")
    assert result == ["apple", "apricot", "avocado"]
    print("  [OK] test_autocomplete_only_matching")

def test_autocomplete_case_sensitive():
    """AK 5: Skiftlageskansligt"""
    words = ["Apple", "apple", "APPLE"]
    result = autocomplete_list(words, "a")
    assert result == ["apple"]
    result2 = autocomplete_list(words, "A")
    assert result2 == ["Apple", "APPLE"]
    print("  [OK] test_autocomplete_case_sensitive")

def test_autocomplete_prefix_too_long():
    """AK 6: Prefix langre an ord ger ingen match"""
    words = ["app", "apple"]
    result = autocomplete_list(words, "application")
    assert result == []
    print("  [OK] test_autocomplete_prefix_too_long")

def test_autocomplete_preserve_order():
    """AK 7: Behall ordning fran originallistan"""
    words = ["zebra", "apple", "ant", "banana", "avocado"]
    result = autocomplete_list(words, "a")
    assert result == ["apple", "ant", "avocado"]
    print("  [OK] test_autocomplete_preserve_order")

# ============================================================
# STEG 2: GREEN - Implementera funktionen (enklaste lösning)
# ============================================================
print("\n[GREEN] Implementera funktionen:")

def autocomplete_list(words, prefix):
    """
    Returnerar alla ord som borjar med angivet prefix.
    
    Args:
        words: Lista av strangar
        prefix: Prefix att matcha mot
        
    Returns:
        Lista av matchande ord i samma ordning som input
    """
    result = []
    for word in words:
        if word.startswith(prefix):
            result.append(word)
    return result

print("  Funktion implementerad: autocomplete_list(words, prefix)")

# ============================================================
# STEG 3: RED - Kör testerna
# ============================================================
print("\n[RED] Kor testerna:")
test_autocomplete_empty_list()
test_autocomplete_empty_prefix()
test_autocomplete_matching_words()
test_autocomplete_only_matching()
test_autocomplete_case_sensitive()
test_autocomplete_prefix_too_long()
test_autocomplete_preserve_order()

# ============================================================
# STEG 4: REFACTOR - Förbättra koden
# ============================================================
print("\n[REFACTOR] Forb attra koden med list comprehension:")

def autocomplete_list_refactored(words, prefix):
    """
    Returnerar alla ord som borjar med angivet prefix.
    Refactored version med list comprehension.
    """
    return [word for word in words if word.startswith(prefix)]

print("  Refactored version: anvander list comprehension")

# Verifiera att refactorad version fungerar identiskt
def verify_refactor():
    """Verifierar att refactoring inte andrat funktionaliteten"""
    test_cases = [
        ([], "a", []),
        (["apple", "banana"], "", ["apple", "banana"]),
        (["apple", "apricot", "banana"], "ap", ["apple", "apricot"]),
        (["Apple", "apple"], "a", ["apple"]),
    ]
    
    for words, prefix, expected in test_cases:
        result_original = autocomplete_list(words, prefix)
        result_refactored = autocomplete_list_refactored(words, prefix)
        assert result_original == expected
        assert result_refactored == expected
    
    print("  [OK] Refactoring verifierad - bada versionerna fungerar identiskt")

verify_refactor()

# ============================================================
# Demo: Interaktiv användning
# ============================================================
print("\n" + "="*60)
print("DEMO: Interaktiv anvandning av autocomplete_list")
print("="*60)

# Programmeringsspråk
languages = [
    "Python", "JavaScript", "Java", "C++", "C#", "PHP", 
    "Ruby", "Go", "Swift", "Kotlin", "Rust", "TypeScript"
]

print("\nProgrammeringssprak:", languages)
print("\nAutocomplete med 'J':")
result = autocomplete_list_refactored(languages, "J")
print("  ->", result)

print("\nAutocomplete med 'Py':")
result = autocomplete_list_refactored(languages, "Py")
print("  ->", result)

print("\nAutocomplete med 'R':")
result = autocomplete_list_refactored(languages, "R")
print("  ->", result)

# Svenska frukter
frukter = [
    "äpple", "apelsin", "banan", "blåbär", "citron", 
    "druva", "fikon", "grape", "hallon", "kiwi"
]

print("\n\nSvenska frukter:", frukter)
print("\nAutocomplete med 'a':")
result = autocomplete_list_refactored(frukter, "a")
print("  ->", result)

print("\nAutocomplete med 'b':")
result = autocomplete_list_refactored(frukter, "b")
print("  ->", result)

print("\n" + "="*60)
print("Sektion 3 Komplett!")
print("   [OK] autocomplete_list implementerad med TDD")
print("   [OK] Alla 7 acceptanskriterier testade")
print("   [OK] RED -> GREEN -> REFACTOR cykeln genomford")
print("   [OK] List comprehension anvand for renare kod")
print("="*60)
