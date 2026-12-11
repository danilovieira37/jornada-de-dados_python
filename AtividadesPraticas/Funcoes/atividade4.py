# Exercício 4 – Calculando a média de avaliações

# Uma plataforma armazena três avaliações dadas por usuários para um produto.

# Crie uma função chamada calcular_media_avaliacoes() que receba três notas e retorne a média entre elas.

# Depois, utilize o resultado retornado pela função para exibir a média das avaliações

# Requisitos:

# Utilize parâmetros e argumentos.
# Adicione type hints.
# Utilize return.
# Adicione uma docstring explicando o que a função recebe e o que retorna.
# Guarde o resultado da função em uma variável antes de exibi-lo.

import statistics

def calcular_media_avaliacoes(
    nota1: float,
    nota2: float,
    nota3: float
) -> float:
    """
    Calcula a media de tres avaliacoes dadas por usuarios para um produto.
    
    Args:
        nota1: Nota da primeira avaliacao.
        nota2: Nota da segunda avaliacao.
        nota3: Nota da terceira avaliacao.
        
    Returns:
        Media final das tres avaliacoes
    """
    
    return statistics.mean([nota1, nota2, nota3])    
    
media_avaliacoes = calcular_media_avaliacoes(7, 9, 8)

print(f"A média das três avaliações foi {media_avaliacoes}.")

