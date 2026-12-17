# Exercício 6 – Convertendo temperatura

# Crie uma função chamada converter_celsius_para_fahrenheit().

# A função deve receber uma temperatura em Celsius e retornar o valor convertido para Fahrenheit.

# Use a fórmula: fahrenheit = (celsius * 9 / 5) + 32

# Depois, armazene o resultado em uma variável e imprima a temperatura convertida.

# Requisitos:

# Receba a temperatura por parâmetro.
# Utilize type hint float.
# A função deve retornar um float.
# Utilize return.
# Adicione uma docstring explicando a função.

def converter_celsius_para_fahrenheit(
    temperatura_em_celsius: float
) -> float:
    """
    Converte a temperatura de Celsius para Fahrenheit.
    
    Args:
        temperatura_em_celsius: temperatura em Celsius.
        
    Returns:
        valor da temperatura convertida para Fahrenheit.
    """
    return (temperatura_em_celsius * 9 / 5) + 32

temperatura_convertida_para_fahrenheit = converter_celsius_para_fahrenheit(23.4)
print(f"Temperatura em Fahrenheit: {temperatura_convertida_para_fahrenheit:.2f} °F")
