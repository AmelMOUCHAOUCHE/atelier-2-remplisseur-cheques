"""Numération en français : écriture des nombres entiers en toutes lettres."""

UNITES = (
    "zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit",
    "neuf", "dix", "onze", "douze", "treize", "quatorze", "quinze", "seize",
)
DIZAINES = {
    1: "dix", 2: "vingt", 3: "trente", 4: "quarante", 5: "cinquante",
    6: "soixante", 7: "septante", 8: "huitante", 9: "nonante",
}

MAXIMUM = 999_999


def en_lettres(nombre: int) -> str:
    """Retourne l'écriture en toutes lettres de `nombre` (de 0 à MAXIMUM)."""
    if nombre < 0 or nombre > 999999:
        raise ValueError(f"Nombre hors limites : {nombre}")
    milliers, reste = divmod(nombre, 1000)
    if milliers == 0:
        return _moins_de_mille(reste)
    return _suivi_de(_mille(milliers), reste)


def _mille(milliers: int) -> str:
    """« mille », « deux mille », « cent vingt mille »… : mille est invariable."""
    if milliers == 1:
        return "mille"
    return f"{_moins_de_mille(milliers, accorde=False)} mille"


def _moins_de_mille(nombre: int, accorde: bool = True) -> str:
    """Épelle un nombre de 0 à 999.

    `accorde` vaut False quand le nombre est suivi de « mille » : « cent » ne
    prend alors pas de s (« deux cent mille »).
    """
    centaines, reste = divmod(nombre, 100)
    if centaines == 0:
        return _moins_de_cent(reste)
    return _suivi_de(_cent(centaines, pluriel=accorde and reste == 0), reste)


def _suivi_de(tete: str, reste: int) -> str:
    """Ajoute à `tete` l'écriture de `reste` (de 0 à 999), sauf si le reste est nul."""
    if reste == 0:
        return tete
    return f"{tete} {_moins_de_mille(reste)}"


def _cent(centaines: int, pluriel: bool) -> str:
    """« cent », « deux cent(s) »… : cent ne prend un s que s'il est multiplié et pluriel."""
    if centaines == 1:
        return "cent"
    return f"{UNITES[centaines]} cent" + ("s" if pluriel else "")


def _moins_de_cent(nombre: int) -> str:
    """Épelle un nombre de 0 à 99."""
    if nombre <= 16:
        return UNITES[nombre]
    dizaine, unite = divmod(nombre, 10)
    if unite == 0:
        return DIZAINES[dizaine]
    liaison = "-et-" if unite == 1 else "-"
    return f"{DIZAINES[dizaine]}{liaison}{UNITES[unite]}"