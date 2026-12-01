"""Numération en français : écriture des nombres entiers en toutes lettres."""

UNITES = (
    "zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit",
    "neuf", "dix", "onze", "douze", "treize", "quatorze", "quinze", "seize",
)

DIZAINES = {
    20: "vingt", 30: "trente", 40: "quarante", 50: "cinquante",
    60: "soixante", 70: "septante", 80: "huitante", 90: "nonante",
}


def en_lettres(nombre: int) -> str:
    """Retourne l'écriture en toutes lettres de `nombre`."""
    if nombre <= 16:
        return UNITES[nombre]
    if nombre in DIZAINES:
        return DIZAINES[nombre]
    return "dix-" + UNITES[nombre - 10]
