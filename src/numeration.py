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


def en_lettres(nombre: int, *, septante: bool = True) -> str:
    """Retourne l'écriture en toutes lettres de `nombre` (de 0 à MAXIMUM)."""
    if not 0 <= nombre <= MAXIMUM:
        raise ValueError(f"Nombre hors limites (0 à {MAXIMUM}) : {nombre}")
    milliers, reste = divmod(nombre, 1000)
    if milliers == 0:
        return _moins_de_mille(reste, septante=septante)
    return _suivi_de(_mille(milliers, septante), reste, septante)


def _mille(milliers: int, septante: bool) -> str:
    """« mille », « deux mille », « cent vingt mille »… : mille est invariable."""
    if milliers == 1:
        return "mille"
    return f"{_moins_de_mille(milliers, accorde=False, septante=septante)} mille"


def _moins_de_mille(nombre: int, accorde: bool = True, septante: bool = True) -> str:
    """Épelle un nombre de 0 à 999.

    `accorde` vaut False quand le nombre est suivi de « mille » : « cent » ne
    prend alors pas de s (« deux cent mille »).
    """
    centaines, reste = divmod(nombre, 100)
    if centaines == 0:
        return _moins_de_cent(reste, septante)
    return _suivi_de(_cent(centaines, pluriel=accorde and reste == 0), reste, septante)


def _suivi_de(tete: str, reste: int, septante: bool) -> str:
    """Ajoute à `tete` l'écriture de `reste` (de 0 à 999), sauf si le reste est nul."""
    if reste == 0:
        return tete
    return f"{tete} {_moins_de_mille(reste, septante=septante)}"


def _cent(centaines: int, pluriel: bool) -> str:
    """« cent », « deux cent(s) »… : cent ne prend un s que s'il est multiplié et pluriel."""
    if centaines == 1:
        return "cent"
    return f"{UNITES[centaines]} cent" + ("s" if pluriel else "")


def _moins_de_cent(nombre: int, septante: bool = True) -> str:
    """Épelle un nombre de 0 à 99."""
    if nombre <= 16:
        return UNITES[nombre]
    if not septante and 70 <= nombre < 80:
        reste = nombre - 60
        liaison = "-et-" if reste == 11 else "-"
        return f"soixante{liaison}{_moins_de_cent(reste)}"
    dizaine, unite = divmod(nombre, 10)
    if unite == 0:
        return DIZAINES[dizaine]
    liaison = "-et-" if unite == 1 else "-"
    return f"{DIZAINES[dizaine]}{liaison}{UNITES[unite]}"