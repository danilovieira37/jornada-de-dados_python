# Exercício 9 – Analisando uma entrega

# Você está desenvolvendo uma pequena parte de um sistema de entregas.

# Crie uma função chamada calcular_tempo_estimado() que receba:

# distância da entrega em quilômetros;
# velocidade média do veículo em km/h.

# A função deve calcular e retornar o tempo estimado da entrega em horas.

# Use: tempo = distancia / velocidade

# Depois, crie uma função chamada classificar_entrega() que receba o tempo calculado e retorne:

# "Entrega rápida" se o tempo for menor ou igual a 1;
# "Entrega normal" se o tempo for maior que 1 e menor ou igual a 3;
# "Entrega demorada" se o tempo for maior que 3.

# Por fim, crie uma terceira função chamada exibir_resumo_entrega() que receba:
# o tempo estimado;
# a classificação.

# Ela deve exibir algo como:
# Tempo estimado: 2.5 horas
# Classificação: Entrega normal


# Requisitos:
# As três funções devem possuir type hints.
# calcular_tempo_estimado() deve retornar float.
# classificar_entrega() deve retornar str.
# exibir_resumo_entrega() deve retornar None.
# Todas devem possuir docstrings.
# O resultado de calcular_tempo_estimado() deve ser utilizado por classificar_entrega().
# Os resultados das duas primeiras funções devem ser utilizados por exibir_resumo_entrega().
# Cada função deve possuir apenas uma responsabilidade.

def calcular_tempo_estimado(
    distancia_entrega_km: float,
    velocidade_media_veiculo_km: float
) -> float:
    """
    Retornar o tempo estimado da entrega em horas.
    
    Args:
        distancia_entrega_km: Informar a distância percorrida em quilômetros.
        velocidade_media_veiculo_km: Informar a velocidade média do veiculo em km/h.
        
    Returns:
        Tempo percorrido estimado em horas.
    """
    if distancia_entrega_km <= 0:
        raise ValueError('O valor da distância percorrida em quilômetros deve ser maior que zero.')
    
    if velocidade_media_veiculo_km <= 0:
        raise ValueError('O valor da velocidade media do veiculo em km deve ser maior que zero.')

    return distancia_entrega_km / velocidade_media_veiculo_km

def classificar_entrega(
    tempo_calculado: float
) -> str:
    """
    Retornar a classificacao da entrega, entre entrega rápida, normal ou demorada.

    Args:
        tempo_calculado: Informar o tempo estimado da entrega em horas.
    
    Returns:
        Classificacao da entrega, entre rápida, normal ou demorada.
    """ 
    if tempo_calculado <= 1:
        classificacao = 'Entrega rápida'
    elif tempo_calculado <= 3:
        classificacao = 'Entrega normal'
    else:
        classificacao = 'Entrega demorada'
    
    return classificacao

def exibir_resumo_entrega(
    tempo_estimado: float,
    classificacao: str
) -> None:
    """
    Exibe os dados de resumo da entrega.

    Args:
        tempo_estimado: Informar o tempo estimado da entrega em horas.
        classificacao: Informar a classificacao da entrega, se foi rápida, normal ou demorada.
    """
    print(f'Tempo estimado: {tempo_estimado:.2f} horas\nClassificação: {classificacao}')

tempo_estimado = calcular_tempo_estimado(150, 180)
classificacao_entrega = classificar_entrega(tempo_estimado)
exibir_resumo_entrega(tempo_estimado, classificacao_entrega)