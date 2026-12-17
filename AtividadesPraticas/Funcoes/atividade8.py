# Exercício 8 – Verificando uma meta de vendas

# Crie uma função chamada calcular_percentual_meta() que receba:
# valor da meta;
# valor vendido.

# A função deve calcular e retornar o percentual da meta que foi atingido.

# Exemplo: percentual = calcular_percentual_meta(10000.0, 7500.0)
# Resultado: 75.0

# Depois, crie uma função chamada exibir_status_meta() que receba esse percentual.

# Ela deve exibir: Meta atingida!
# caso o percentual seja maior ou igual a 100.

# Caso contrário, deve exibir: Meta ainda não atingida.

# Requisitos:
# Utilize type hints.
# calcular_percentual_meta() deve retornar float.
# exibir_status_meta() deve retornar None.
# Utilize o valor retornado por uma função como argumento da outra.
# Adicione docstrings nas duas funções.
# Não repita o cálculo do percentual fora da função.

def calcular_percentual_meta(
    valor_meta: float,
    valor_vendido: float
) -> float:
    """
    Retorna percentual da meta que foi atingido.
    
    Args:
        valor_meta: Informar o valor da meta de vendas.
        valor_vendido: Informar o valor vendido.
        
    Returns:
        atingimento da meta de vendas em percentual.
    """
    if valor_meta <= 0:
        raise ValueError('O valor da meta deve ser maior que zero.')
    
    return (valor_vendido / valor_meta) * 100

def exibir_status_meta(
    resultado_atingimento_meta: float
) -> None:
    """
    Exibe se a meta foi atingida ou não.
    
    Args:
        resultado_atingimento_meta: Informar o resultado da apuração do atingimento da meta.
    """
    if resultado_atingimento_meta >= 100:
        print('Meta atingida!')
    else:
        print('Meta ainda não atingida.')

apuracao_atingimento_meta_vendas = calcular_percentual_meta(10000, 11000)
exibir_status_meta(apuracao_atingimento_meta_vendas)