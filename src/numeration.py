"""Numération en français : écriture des nombres entiers en toutes lettres."""
UNITES = (
 "zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit",
 "neuf", "dix", "onze", "douze", "treize", "quatorze", "quinze", "seize", )

def en_lettres(nombre: int) -> str:
 """Retourne l'écriture en toutes lettres de `nombre`."""
 
 return UNITES[nombre]
