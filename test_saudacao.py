from meu_pacote import dizer_ola

def test_dizer_ola_com_nome():
    assert dizer_ola("Fernando") == "Olá, Fernando!"

def test_dizer_ola_vazio():
    assert dizer_ola("") == "Olá!"