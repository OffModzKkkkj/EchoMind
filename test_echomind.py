import os
import pytest

def test_main_script_exists():
    """Verifica se o script principal (main.py) existe"""
    assert os.path.exists("main.py"), "O script principal (main.py) não foi encontrado."

def test_requirements_file_exists():
    """Verifica se o arquivo requirements.txt existe"""
    assert os.path.exists("requirements.txt"), "O arquivo requirements.txt não foi encontrado."

# Adicione mais testes aqui conforme o código real do EchoMind for desenvolvido
# Por exemplo:
# def test_memory_retrieval_function():
#     from echomind.memory_manager import retrieve_memory
#     result = retrieve_memory("hello")
#     assert "response" in result
