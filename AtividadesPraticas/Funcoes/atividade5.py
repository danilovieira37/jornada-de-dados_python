# Exercício 5 – Processando um pedido

# Você precisa criar duas funções para representar uma pequena parte de um sistema de pedidos.

# A primeira função deve se chamar: calcular_valor_final()

# Ela deve receber:

# preço unitário;
# quantidade;
# desconto em formato decimal.
# Por exemplo, 0.10 representa 10% de desconto.

# A função deve calcular e retornar o valor final do pedido após o desconto.

# Depois, crie uma segunda função chamada: exibir_resumo_pedido()

# Ela deve receber:
# número do pedido;
# valor final.

# E exibir uma mensagem como: Pedido #1025 finalizado. Total: R$ 270.00

# Requisitos:
# As duas funções devem possuir type hints.
# calcular_valor_final() deve retornar um float.
# exibir_resumo_pedido() deve retornar None.
# As duas funções devem possuir docstrings.
# O valor retornado por calcular_valor_final() deve ser passado como argumento para exibir_resumo_pedido().
# Não faça o cálculo diretamente fora da função.

def calcular_valor_final(
    preco_unitario: float,
    quantidade: int,
    desconto: float
) -> float:
    """
    Calcula o valor final do pedido após o desconto.
    
    Args:
        preco_unitario: preco unitario do item.
        quantidade: quantidade do item.
        desconto: desconto aplicado no item, ex.: 0.10 para 10%).
        
    Returns:
        valor final do pedido após o desconto.
    """
    
    return float((preco_unitario * quantidade) * (1 - desconto))

def exibir_resumo_pedido(
    numero_pedido: int,
    valor_final: float
) -> None:
    """
    Exibe o resumo do pedido.
    
    Args:
        numero_pedido: registra o numero do pedido.
        valor_final: Registra o valor final do pedido.
    
    """

    print(f"Pedido #{numero_pedido} finalizado. Total: R$ {valor_final:.2f}")

total_pedido = calcular_valor_final(100, 2, 0.10)

exibir_resumo_pedido(1052, total_pedido)