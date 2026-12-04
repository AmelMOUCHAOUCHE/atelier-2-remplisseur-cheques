"""Numération en français : écriture des nombres entiers en toutes lettres."""

UNITES = (
    "zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit",
    "neuf", "dix", "onze", "douze", "treize", "quatorze", "quinze", "seize",
)
DIZAINES = {
    1: "dix", 2: "vingt", 3: "trente", 4: "quarante", 5: "cinquante",
    6: "soixante", 7: "septante", 8: "huitante", 9: "nonante",
}


def en_lettres(nombre: int) -> str:
    """Retourne l'écriture en toutes lettres de `nombre`."""
    if nombre >= 100:
        reste = nombre - 100
        if reste == 0:
            return "cent"
        return "cent " + en_lettres(reste)
    if nombre <= 16:
        return UNITES[nombre]
    dizaine, unite = divmod(nombre, 10)
    if unite == 0:
        return DIZAINES[dizaine]
    liaison = "-et-" if unite == 1 else "-"
    return f"{DIZAINES[dizaine]}{liaison}{UNITES[unite]}"