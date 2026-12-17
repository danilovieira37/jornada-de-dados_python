# Exercício 7 – Calculando consumo médio

# Um veículo percorreu determinada distância utilizando uma quantidade de combustível.

# Crie uma função chamada calcular_consumo_medio() que receba:

# distância percorrida em quilômetros;
# quantidade de litros utilizados.

# A função deve retornar quantos quilômetros o veículo percorreu por litro.

# Exemplo: consumo = calcular_consumo_medio(420.0, 35.0)
# Resultado: 12.0

# Depois, crie uma segunda função chamada exibir_consumo() que receba o resultado e exiba: Consumo médio: {resultado} km/l

# Requisitos:
# As duas funções devem possuir type hints.
# calcular_consumo_medio() deve retornar float.
# exibir_consumo() deve retornar None.
# As duas funções devem possuir docstrings.
# O resultado da primeira função deve ser passado como argumento para a segunda.

def calcular_consumo_medio(
    distancia_percorrida_em_km: float,
    quantidade_litros_utilizados: float
) -> float:
    """
    Retorna quantos quilômetros o veículo percorreu por litro.
    
    Args:
        distancia_percorrida_em_km: Informar a distancia percorrida em quilômetros.
        quantidade_litros_utilizados: Informar a quantidade de litros que foi utilizado.
        
    Returns:
        valor do consumo médio.
    """
    if quantidade_litros_utilizados <= 0:
        raise ValueError("A quantidade de litros deve ser maior que zero.")
    
    return distancia_percorrida_em_km / quantidade_litros_utilizados

def exibir_consumo(
    resultado_consumo_medio: float
) -> None:
    """
    Exibe o consumo médio formatado no console.

    Args:
        resultado_consumo_medio: Valor do consumo médio em km/l.
    """
    print(f"Consumo médio: {resultado_consumo_medio} km/l")

consumo_medio = calcular_consumo_medio(420, 35)
exibir_consumo(consumo_medio)