"""Tests unitaires du module numeration (développé en TDD)."""
import pytest

from numeration import en_lettres


class TestEnLettres:
    """Tests de en_lettres (1 fonction testée = 1 classe de test)."""

    @pytest.mark.parametrize("nombre, attendu", [
        (0, "zéro"), (1, "un"), (2, "deux"), (3, "trois"), (4, "quatre"),
        (5, "cinq"), (6, "six"), (7, "sept"), (8, "huit"), (9, "neuf"),
        (10, "dix"), (11, "onze"), (12, "douze"), (13, "treize"),
        (14, "quatorze"), (15, "quinze"), (16, "seize"),
    ])
    def test_de_zero_a_seize(self, nombre, attendu):
        assert en_lettres(nombre) == attendu

    @pytest.mark.parametrize("nombre, attendu", [
        (17, "dix-sept"), (18, "dix-huit"), (19, "dix-neuf"),
    ])
    def test_dix_sept_a_dix_neuf(self, nombre, attendu):
        assert en_lettres(nombre) == attendu

    @pytest.mark.parametrize("nombre, attendu", [
        (20, "vingt"), (30, "trente"), (40, "quarante"), (50, "cinquante"),
        (60, "soixante"), (70, "septante"), (80, "huitante"), (90, "nonante"),
    ])
    def test_dizaines_rondes(self, nombre, attendu):
        assert en_lettres(nombre) == attendu

    @pytest.mark.parametrize("nombre, attendu", [
        (22, "vingt-deux"), (35, "trente-cinq"), (47, "quarante-sept"),
        (58, "cinquante-huit"), (63, "soixante-trois"), (76, "septante-six"),
        (84, "huitante-quatre"), (99, "nonante-neuf"),
    ])
    def test_dizaines_composees(self, nombre, attendu):
        assert en_lettres(nombre) == attendu

    @pytest.mark.parametrize("nombre, attendu", [
        (21, "vingt-et-un"), (31, "trente-et-un"), (41, "quarante-et-un"),
        (51, "cinquante-et-un"), (61, "soixante-et-un"), (71, "septante-et-un"),
        (81, "huitante-et-un"), (91, "nonante-et-un"),
    ])
    def test_et_un(self, nombre, attendu):
        assert en_lettres(nombre) == attendu

    @pytest.mark.parametrize("nombre, attendu", [
        (100, "cent"), (101, "cent un"), (110, "cent dix"), (117, "cent dix-sept"),
        (121, "cent vingt-et-un"), (199, "cent nonante-neuf"),
    ])
    def test_cent_a_cent_nonante_neuf(self, nombre, attendu):
        assert en_lettres(nombre) == attendu

    @pytest.mark.parametrize("nombre, attendu", [
        (201, "deux cent un"), (321, "trois cent vingt-et-un"),
        (550, "cinq cent cinquante"), (999, "neuf cent nonante-neuf"),
    ])
    def test_autres_centaines(self, nombre, attendu):
        assert en_lettres(nombre) == attendu

    
    @pytest.mark.parametrize("nombre, attendu", [
        (200, "deux cents"), (300, "trois cents"), (900, "neuf cents"),
    ])
    def test_centaines_pile_au_pluriel(self, nombre, attendu):
        assert en_lettres(nombre) == attendu

    
    @pytest.mark.parametrize("nombre, attendu", [
        (1000, "mille"), (1001, "mille un"), (1100, "mille cent"),
        (1200, "mille deux cents"), (1999, "mille neuf cent nonante-neuf"),
    ])
    def test_mille_a_mille_neuf_cent_nonante_neuf(self, nombre, attendu):
        assert en_lettres(nombre) == attendu

    
    @pytest.mark.parametrize("nombre, attendu", [
        (2000, "deux mille"), (2001, "deux mille un"),
        (5432, "cinq mille quatre cent trente-deux"),
        (9999, "neuf mille neuf cent nonante-neuf"),
    ])
    def test_milliers(self, nombre, attendu):
        assert en_lettres(nombre) == attendu
    
    @pytest.mark.parametrize("nombre, attendu", [
        (10000, "dix mille"), (17000, "dix-sept mille"), (21000, "vingt-et-un mille"),
        (80000, "huitante mille"), (99999, "nonante-neuf mille neuf cent nonante-neuf"),
        (100000, "cent mille"), (101000, "cent un mille"),
        (999999, "neuf cent nonante-neuf mille neuf cent nonante-neuf"),
    ])
    def test_dizaines_et_centaines_de_milliers(self, nombre, attendu):
        assert en_lettres(nombre) == attendu

    
    @pytest.mark.parametrize("nombre, attendu", [
        (200000, "deux cent mille"), (900000, "neuf cent mille"),
        (300200, "trois cent mille deux cents"),
    ])
    def test_cent_invariable_devant_mille(self, nombre, attendu):
        assert en_lettres(nombre) == attendu

    
    @pytest.mark.parametrize("nombre", [-1, 1_000_000])
    def test_hors_limites(self, nombre):
        with pytest.raises(ValueError, match="hors limites"):
            en_lettres(nombre)

    
    @pytest.mark.parametrize("nombre, attendu", [
        (70, "soixante-dix"), (71, "soixante-et-onze"), (72, "soixante-douze"),
        (77, "soixante-dix-sept"), (79, "soixante-dix-neuf"),
        (170, "cent soixante-dix"), (71000, "soixante-et-onze mille"),
    ])
    def test_option_soixante_dix(self, nombre, attendu):
        assert en_lettres(nombre, septante=False) == attendu

    
    @pytest.mark.parametrize("nombre, attendu", [
        (80, "quatre-vingts"), (81, "quatre-vingt-un"), (85, "quatre-vingt-cinq"),
        (89, "quatre-vingt-neuf"), (180, "cent quatre-vingts"),
        (80000, "quatre-vingt mille"), (280000, "deux cent quatre-vingt mille"),
    ])
    def test_option_quatre_vingts(self, nombre, attendu):
        assert en_lettres(nombre, huitante=False) == attendu

    
    @pytest.mark.parametrize("nombre, attendu", [
        (90, "quatre-vingt-dix"), (91, "quatre-vingt-onze"),
        (97, "quatre-vingt-dix-sept"), (99, "quatre-vingt-dix-neuf"),
        (90000, "quatre-vingt-dix mille"),
    ])
    def test_option_quatre_vingt_dix(self, nombre, attendu):
        assert en_lettres(nombre, nonante=False) == attendu

    @pytest.mark.parametrize("nombre, attendu", [
        (71, "soixante-et-onze"), (80, "quatre-vingts"), (91, "quatre-vingt-onze"),
        (1980, "mille neuf cent quatre-vingts"),
        (371981, "trois cent soixante-et-onze mille neuf cent quatre-vingt-un"),
    ])
    def test_francais_de_france(self, nombre, attendu):
        assert en_lettres(nombre, septante=False, huitante=False, nonante=False) == attendu

    @pytest.mark.parametrize("nombre, attendu", [
        (70, "septante"), (80, "quatre-vingts"), (90, "nonante"), (99, "nonante-neuf"),
    ])
    def test_francais_de_belgique(self, nombre, attendu):
        assert en_lettres(nombre, huitante=False) == attendu