# Testes de protocolo e pratica de testes

import pytest
from chat.protocolo import codificar, decodificar

# Testando a funcao de codificar, deve retornar os bytes eu acho, seila
def test_codificar_tamanho():
    assert len(codificar("oi")) == 3
    # Resultado: src/tests/test_protocolo.py::test_codificar_tamanho PASSED [ 50%]

def test_codificar_resultado():
    assert codificar("oi") == b'oi\n'
    # Resultado: src/tests/test_protocolo.py::test_codificar_resultado PASSED [100%]
    
@pytest.mark.parametrize("texto, byte", [
    ("oi", b'oi\n'), 
    ("ação", b'a\xc3\xa7\xc3\xa3o\n'),  
    ("coração", b'cora\xc3\xa7\xc3\xa3o\n')
    ])
def test_codificar_textos(texto, byte):
    assert codificar(texto) == byte

@pytest.mark.parametrize("entrada", [
    "\n", 
    "oi\n", 
    "oi\ntchau", 
    "oi\ntchau\n"
    ])
def test_texto_sem_fim(entrada):
    with pytest.raises(ValueError, match="Mensagem invalida"):
        codificar(entrada)

# O que esses 5 Testes pegam? Basicamente batem o que vai com o que e esperado voltar, nao sei que tipo de bug pode acontecer aq, ai fica foda fazer teste karai kkkk

@pytest.mark.parametrize("esperado, buffer", [
    ((['oi'], b''), b'oi\n'), 
    ((['ação'], b''), b'a\xc3\xa7\xc3\xa3o\n'), 
    ((['oi', 'tchau'], b''), b'oi\ntchau\n'), 
    (([], b'tch'), b'tch'), 
    (([], b''), b''),
    ((['a'], b'\xc3'), b'a\n\xc3')
    ])
def test_decodificar_textos(esperado, buffer):
    assert decodificar(buffer) == esperado

# Teste de decodificacao com sobra
def test_decodificar_sobra():
    assert decodificar(b'cora\xc3\xa7\xc3\xa3o\n\xc3\xa7\xc3\xa3o') == (['coração'], b'\xc3\xa7\xc3\xa3o')