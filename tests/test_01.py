import pytest
from ex_01 import Carro, Bicicleta


def test_carro_recebe_5_retorna_capacidade_5():
    carro = Carro(5)
    assert carro.capacidade == 5

def test_mover_carro_retorna_a_string_correta():
    carro = Carro(5)
    resposta = carro.mover()
    assert resposta == 'O carro está se movendo com até 5 passageiros'

def test_mover_bicicleta_retorna_a_string_correta():
    bicicleta = Bicicleta(5)
    resposta = bicicleta.mover()
    assert resposta == 'A bicicleta está se movendo com até 5 pessoas'

def test_quando_inserir_valor_neg_no_carro():
    with pytest.raises(ValueError, match="A capacidade não pode ser negativa"):
            Carro(-5)
