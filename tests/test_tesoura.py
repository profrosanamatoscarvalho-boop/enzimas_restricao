import pytest
from app.tesoura import TesouraMolecular

def test_cortar_fita_dna():
    enzima = TesouraMolecular("EcoRI")
    assert enzima.executar_corte("CCGAATTCCG") == ["CCG", "AATTCCG"]

def test_mapear_multiplos_sitios():
    # Colocando o sitio GAATTC duas vezes na fita
    enzima = TesouraMolecular("EcoRI")
    fita_dupla = "GAATTCATCGGAATTC"
    assert enzima.encontrar_posicoes_dos_sitios(fita_dupla) == [0, 10]

def test_erro_enzima_desconhecida():
    with pytest.raises(ValueError):
        TesouraMolecular("NotRealEnzyme")