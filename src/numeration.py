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
MAXIMUM = 999_999


def en_lettres(nombre: int, *, septante: bool = True, huitante: bool = True) -> str:
    """Retourne l'écriture en toutes lettres de `nombre` (de 0 à MAXIMUM)."""
    if not 0 <= nombre <= MAXIMUM:
        raise ValueError(f"Nombre hors limites (0 à {MAXIMUM}) : {nombre}")
    return _Epeleur(septante=septante, huitante=huitante).epeler(nombre)


class _Epeleur:
    """Épelle un nombre selon les options de formulation choisies."""

    def __init__(self, septante: bool, huitante: bool):
        # dizaine -> (mot racine, valeur de la racine)
        self._racines = {dizaine: (mot, dizaine * 10) for dizaine, mot in DIZAINES.items()}
        if not septante:
            self._racines[7] = ("soixante", 60)
        if not huitante:
            self._racines[8] = ("quatre-vingt", 80)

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

    def _moins_de_cent(self, nombre: int, accorde: bool = True) -> str:
        """Épelle un nombre de 0 à 99 : racine de la dizaine + reste (« soixante-et-onze »)."""
        if nombre <= 16:
            return UNITES[nombre]
        racine, valeur = self._racines[nombre // 10]
        reste = nombre - valeur
        if reste == 0:
            if racine == "quatre-vingt" and accorde:
                return "quatre-vingts"
            return racine
        liaison = "-et-" if reste in (1, 11) and racine != "quatre-vingt" else "-"
        return f"{racine}{liaison}{self._moins_de_cent(reste)}"


def _cent(centaines: int, pluriel: bool) -> str:
    """« cent », « deux cent(s) »… : cent ne prend un s que s'il est multiplié et pluriel."""
    if centaines == 1:
        return "cent"
    return f"{UNITES[centaines]} cent" + ("s" if pluriel else "")