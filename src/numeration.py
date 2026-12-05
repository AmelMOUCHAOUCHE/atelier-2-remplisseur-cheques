"""Numération en français : écriture des nombres entiers en toutes lettres.

Par défaut, formulation suisse (septante, huitante, nonante) ; des options
permettent de choisir les formes soixante-dix, quatre-vingts et quatre-vingt-dix.
"""

UNITES = (
    "zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit",
    "neuf", "dix", "onze", "douze", "treize", "quatorze", "quinze", "seize",
)
DIZAINES = {
    1: "dix", 2: "vingt", 3: "trente", 4: "quarante", 5: "cinquante",
    6: "soixante", 7: "septante", 8: "huitante", 9: "nonante",
}
QUATRE_VINGT = "quatre-vingt"
# Formes « soixante-dix / quatre-vingts / quatre-vingt-dix » : dizaine -> (racine, valeur)
ALTERNATIVES = {7: ("soixante", 60), 8: (QUATRE_VINGT, 80), 9: (QUATRE_VINGT, 80)}
MAXIMUM = 999_999


def en_lettres(
    nombre: int, *, septante: bool = True, huitante: bool = True, nonante: bool = True
) -> str:
    """Retourne l'écriture en toutes lettres de `nombre` (de 0 à MAXIMUM)."""
    if not 0 <= nombre <= MAXIMUM:
        raise ValueError(f"Nombre hors limites (0 à {MAXIMUM}) : {nombre}")
    return _Epeleur(septante=septante, huitante=huitante, nonante=nonante).epeler(nombre)


class _Epeleur:
    """Épelle un nombre selon les options de formulation choisies."""

    def __init__(self, septante: bool, huitante: bool, nonante: bool):
        # dizaine -> (racine, valeur de la racine), selon les options choisies
        forme_simple = {7: septante, 8: huitante, 9: nonante}
        self._racines = {
            dizaine: (mot, dizaine * 10) if forme_simple.get(dizaine, True) else ALTERNATIVES[dizaine]
            for dizaine, mot in DIZAINES.items()
        }

    def epeler(self, nombre: int) -> str:
        milliers, reste = divmod(nombre, 1000)
        if milliers == 0:
            return self._moins_de_mille(reste)
        return self._suivi_de(self._mille(milliers), reste)

    def _mille(self, milliers: int) -> str:
        """« mille », « deux mille », « cent vingt mille »… : mille est invariable."""
        if milliers == 1:
            return "mille"
        return f"{self._moins_de_mille(milliers, accorde=False)} mille"

    def _moins_de_mille(self, nombre: int, accorde: bool = True) -> str:
        """Épelle un nombre de 0 à 999.

        `accorde` vaut False quand le nombre est suivi de « mille » : « cent » ne
        prend alors pas de s (« deux cent mille »).
        """
        centaines, reste = divmod(nombre, 100)
        if centaines == 0:
            return self._moins_de_cent(reste, accorde)
        return self._suivi_de(_cent(centaines, pluriel=accorde and reste == 0), reste, accorde)

    def _suivi_de(self, tete: str, reste: int, accorde: bool = True) -> str:
        """Ajoute à `tete` l'écriture de `reste` (de 0 à 999), sauf si le reste est nul."""
        if reste == 0:
            return tete
        return f"{tete} {self._moins_de_mille(reste, accorde)}"

    def _moins_de_cent(self, nombre: int, accorde: bool) -> str:
        """Épelle un nombre de 0 à 99 : racine de la dizaine + reste (« soixante-et-onze »)."""
        if nombre <= 16:
            return UNITES[nombre]
        racine, valeur = self._racines[nombre // 10]
        reste = nombre - valeur
        if reste == 0:
            return _accorde(racine, pluriel=accorde and racine == QUATRE_VINGT)
        liaison = "-et-" if reste in (1, 11) and racine != QUATRE_VINGT else "-"
        return f"{racine}{liaison}{self._moins_de_cent(reste, accorde)}"


def _cent(centaines: int, pluriel: bool) -> str:
    """« cent », « deux cent(s) »… : cent ne prend un s que s'il est multiplié et pluriel."""
    if centaines == 1:
        return "cent"
    return _accorde(f"{UNITES[centaines]} cent", pluriel)


def _accorde(mot: str, pluriel: bool) -> str:
    """Ajoute le s du pluriel (« deux cents », « quatre-vingts »)."""
    return f"{mot}s" if pluriel else mot