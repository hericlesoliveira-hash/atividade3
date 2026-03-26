"""
Lista de Exercícios - Prof. Denini Gabriel
Questões 1 a 18 (Matrizes e Recursão - Completo)
Resolvida em Python
"""

import math

# ==============================================================================
# Parte I: Matrizes (Questões 1 a 10)
# ==============================================================================

# ------------------------------------------------------------------------------
# Questão 1: Soma de todos os elementos
# ------------------------------------------------------------------------------

def soma_matriz(matriz):
    """Calcula a soma de todos os elementos de uma matriz."""
    soma = 0
    for linha in matriz:
        for elemento in linha:
            soma += elemento
    return soma

# Exemplo:
# Entrada: [[1, 2], [3, 4]]
# Saída: 10


# ------------------------------------------------------------------------------
# Questão 2: Maior elemento
# ------------------------------------------------------------------------------

def maior_elemento(matriz):
    """Retorna o maior valor presente na matriz."""
    if not matriz:
        return None
    
    maior = matriz[0][0]
    for linha in matriz:
        for elemento in linha:
            if elemento > maior:
                maior = elemento
    return maior

# Exemplo:
# Entrada: [[3, 7], [2, 9], [5, 1]]
# Saída: 9


# ------------------------------------------------------------------------------
# Questão 3: Soma da diagonal principal
# ------------------------------------------------------------------------------

def soma_diagonal_principal(matriz):
    """Calcula a soma dos elementos da diagonal principal de uma matriz quadrada."""
    soma = 0
    for i in range(len(matriz)):
        soma += matriz[i][i]
    return soma

# Exemplo:
# Entrada: [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# Saída: 15


# ------------------------------------------------------------------------------
# Questão 4: Transposta
# ------------------------------------------------------------------------------

def transposta(matriz):
    """Retorna a matriz transposta."""
    if not matriz:
        return []
    
    m = len(matriz)          # número de linhas
    n = len(matriz[0])       # número de colunas
    
    transposta_matriz = []
    for j in range(n):
        novaLinha = []
        for i in range(m):
            novaLinha.append(matriz[i][j])
        transposta_matriz.append(novaLinha)
    
    return transposta_matriz

# Exemplo:
# Entrada: [[1, 2, 3], [4, 5, 6]]
# Saída: [[1, 4], [2, 5], [3, 6]]


# ------------------------------------------------------------------------------
# Questão 5: Multiplicação por escalar
# ------------------------------------------------------------------------------

def multiplicacao_escalar(matriz, k):
    """Retorna uma nova matriz onde cada elemento foi multiplicado por k."""
    nova_matriz = []
    for linha in matriz:
        nova_linha = []
        for elemento in linha:
            nova_linha.append(elemento * k)
        nova_matriz.append(nova_linha)
    return nova_matriz

# Exemplo:
# Entrada: [[1, 2], [3, 4]], k = 3
# Saída: [[3, 6], [9, 12]]


# ------------------------------------------------------------------------------
# Questão 6: Verificar matriz identidade
# ------------------------------------------------------------------------------

def eh_matriz_identidade(matriz):
    """Verifica se uma matriz quadrada é a matriz identidade."""
    n = len(matriz)
    
    # Verifica se é quadrada
    for i in range(n):
        if len(matriz[i]) != n:
            return False
    
    # Verifica os elementos
    for i in range(n):
        for j in range(n):
            if i == j:  # diagonal principal
                if matriz[i][j] != 1:
                    return False
            else:       # fora da diagonal
                if matriz[i][j] != 0:
                    return False
    
    return True

# Exemplo 1:
# Entrada: [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
# Saída: True

# Exemplo 2:
# Entrada: [[1, 0], [1, 1]]
# Saída: False


# ------------------------------------------------------------------------------
# Questão 7: Soma de duas matrizes
# ------------------------------------------------------------------------------

def soma_matrizes(A, B):
    """Soma duas matrizes de mesma dimensão elemento a elemento."""
    m = len(A)
    n = len(A[0])
    
    matriz_soma = []
    for i in range(m):
        novaLinha = []
        for j in range(n):
            novaLinha.append(A[i][j] + B[i][j])
        matriz_soma.append(novaLinha)
    
    return matriz_soma

# Exemplo:
# Entrada: A = [[1, 2], [3, 4]], B = [[5, 6], [7, 8]]
# Saída: [[6, 8], [10, 12]]


# ------------------------------------------------------------------------------
# Questão 8: Contar elementos maiores que um valor
# ------------------------------------------------------------------------------

def contar_maiores(matriz, X):
    """Conta quantos elementos da matriz são estritamente maiores que X."""
    contador = 0
    for linha in matriz:
        for elemento in linha:
            if elemento > X:
                contador += 1
    return contador

# Exemplo:
# Entrada: [[1, 5, 3], [8, 2, 7]], X = 4
# Saída: 3 (elementos: 5, 8 e 7)


# ------------------------------------------------------------------------------
# Questão 9: Linha com maior soma
# ------------------------------------------------------------------------------

def linha_maior_soma(matriz):
    """Retorna o índice (posição) da linha cuja soma de elementos é a maior."""
    if not matriz:
        return -1
    
    maior_soma = -float('inf')
    indice_maior = -1
    
    for i, linha in enumerate(matriz):
        # Calcula a soma da linha atual
        soma_atual = 0
        for elemento in linha:
            soma_atual += elemento
        
        # Verifica se é a maior soma encontrada
        if soma_atual > maior_soma:
            maior_soma = soma_atual
            indice_maior = i
    
    return indice_maior

# Exemplo:
# Entrada: [[1, 2, 3], [9, 0, 1], [4, 4, 4]]
# Linha 0: soma = 6
# Linha 1: soma = 10 (maior)
# Linha 2: soma = 12
# Saída: 1


# ------------------------------------------------------------------------------
# Questão 10: Média de todos os elementos
# ------------------------------------------------------------------------------

def media_matriz(matriz):
    """Calcula a média aritmética de todos os elementos da matriz."""
    total_elementos = 0
    soma = 0
    
    for linha in matriz:
        for elemento in linha:
            soma += elemento
            total_elementos += 1
    
    if total_elementos == 0:
        return 0.0
    
    return soma / total_elementos

# Exemplo:
# Entrada: [[2, 4], [6, 8]]
# Soma = 2+4+6+8 = 20
# Total elementos = 4
# Média = 20/4 = 5.0
# Saída: 5.0


# ==============================================================================
# Parte II: Recursão (Questões 11 a 18)
# ==============================================================================
# ATENÇÃO: Todas as funções desta parte são estritamente recursivas,
# NÃO UTILIZAM laços de repetição (for, while)

# ------------------------------------------------------------------------------
# Questão 11: Fatorial
# ------------------------------------------------------------------------------

def fatorial(n):
    """
    Calcula o fatorial de n recursivamente.
    Não utiliza laços de repetição.
    """
    # Caso base: fatorial de 0 é 1
    if n == 0:
        return 1
    
    # Caso recursivo: n! = n * (n-1)!
    return n * fatorial(n - 1)

# Exemplo:
# Entrada: 5
# Cálculo: 5 * 4 * 3 * 2 * 1 = 120
# Saída: 120


# ------------------------------------------------------------------------------
# Questão 12: Fibonacci
# ------------------------------------------------------------------------------

def fibonacci(n):
    """
    Retorna o n-ésimo termo da sequência de Fibonacci recursivamente.
    F(0) = 0, F(1) = 1, F(n) = F(n-1) + F(n-2)
    Não utiliza laços de repetição.
    """
    # Casos base
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    # Caso recursivo: F(n) = F(n-1) + F(n-2)
    return fibonacci(n - 1) + fibonacci(n - 2)

# Exemplo:
# Sequência: F(0)=0, F(1)=1, F(2)=1, F(3)=2, F(4)=3, F(5)=5, F(6)=8
# Entrada: 6
# Saída: 8


# ------------------------------------------------------------------------------
# Questão 13: Soma de 1 até n
# ------------------------------------------------------------------------------

def soma_ate_n(n):
    """
    Calcula a soma de 1 + 2 + ... + n usando recursão.
    Não utiliza laços de repetição.
    """
    # Caso base: soma até 0 é 0
    if n <= 0:
        return 0
    
    # Caso recursivo: soma(n) = n + soma(n-1)
    return n + soma_ate_n(n - 1)

# Exemplo:
# Entrada: 10
# Cálculo: 10+9+8+7+6+5+4+3+2+1 = 55
# Saída: 55


# ------------------------------------------------------------------------------
# Questão 14: Potência inteira
# ------------------------------------------------------------------------------

def potencia(b, e):
    """
    Calcula b^e (base elevada ao expoente) usando recursão.
    Assume e >= 0.
    Não utiliza laços de repetição.
    """
    # Caso base: qualquer número elevado a 0 é 1
    if e == 0:
        return 1
    
    # Caso recursivo: b^e = b * b^(e-1)
    return b * potencia(b, e - 1)

# Exemplo:
# Entrada: b = 2, e = 10
# Cálculo: 2^10 = 1024
# Saída: 1024


# ------------------------------------------------------------------------------
# Questão 15: Contar dígitos
# ------------------------------------------------------------------------------

def contar_digitos(n):
    """
    Conta a quantidade de dígitos de um inteiro positivo usando recursão.
    Não utiliza laços de repetição.
    """
    # Trata números negativos convertendo para positivo
    if n < 0:
        n = -n
    
    # Caso base: números menores que 10 têm 1 dígito
    if n < 10:
        return 1
    
    # Caso recursivo: 1 + quantidade de dígitos do número dividido por 10
    return 1 + contar_digitos(n // 10)

# Exemplo:
# Entrada: 4823
# Processo: 4823 -> 1 + contar_digitos(482) -> 1 + (1 + contar_digitos(48)) -> ...
# Saída: 4


# ------------------------------------------------------------------------------
# Questão 16: Inverter string
# ------------------------------------------------------------------------------

def inverter_string(s):
    """
    Retorna a string invertida usando recursão.
    Não utiliza funções prontas de inversão.
    Não utiliza laços de repetição.
    """
    # Caso base: strings vazias ou com 1 caractere já estão invertidas
    if len(s) <= 1:
        return s
    
    # Caso recursivo: inverte o restante e adiciona o primeiro caractere no final
    # Exemplo: inverter("python") = inverter("ython") + "p"
    return inverter_string(s[1:]) + s[0]

# Exemplo:
# Entrada: "python"
# Processo: inverter("ython") + "p" -> (inverter("thon") + "y") + "p" -> ...
# Saída: "nohtyp"


# ------------------------------------------------------------------------------
# Questão 17: Verificar palíndromo
# ------------------------------------------------------------------------------

def eh_palindromo(s):
    """
    Verifica recursivamente se uma string é um palíndromo.
    Desconsidera diferenças entre maiúsculas e minúsculas.
    Não utiliza laços de repetição.
    """
    # Converte para minúsculas para comparação case-insensitive
    s = s.lower()
    
    # Caso base: strings vazias ou com 1 caractere são palíndromos
    if len(s) <= 1:
        return True
    
    # Verifica se o primeiro e o último caracteres são iguais
    if s[0] != s[-1]:
        return False
    
    # Caso recursivo: verifica a substring sem o primeiro e último caracteres
    return eh_palindromo(s[1:-1])

# Exemplo 1:
# Entrada: "radar"
# Processo: 'r' == 'r' -> eh_palindromo("ada") -> 'a' == 'a' -> eh_palindromo("d") -> True
# Saída: True

# Exemplo 2:
# Entrada: "mundo"
# Processo: 'm' != 'o' -> False
# Saída: False


# ------------------------------------------------------------------------------
# Questão 18: Soma dos dígitos
# ------------------------------------------------------------------------------

def soma_digitos(n):
    """
    Calcula a soma dos dígitos de um inteiro positivo usando recursão.
    Não utiliza laços de repetição.
    """
    # Trata números negativos convertendo para positivo
    if n < 0:
        n = -n
    
    # Caso base: números menores que 10 retornam o próprio número
    if n < 10:
        return n
    
    # Caso recursivo: último dígito + soma dos dígitos do restante
    # Exemplo: 1234 = 4 + soma_digitos(123)
    return (n % 10) + soma_digitos(n // 10)

# Exemplo:
# Entrada: 1234
# Processo: 4 + soma_digitos(123) -> 4 + (3 + soma_digitos(12)) -> 4 + (3 + (2 + soma_digitos(1))) -> 4+3+2+1 = 10
# Saída: 10


# ==============================================================================
# Testes (executados se o arquivo for rodado diretamente)
# ==============================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("TESTES - QUESTÕES 1 A 18 (COMPLETO)")
    print("=" * 70)
    
    # Testes - Questões 1 a 10 (Matrizes)
    print("\n" + "-" * 50)
    print("PARTE I - MATRIZES (Questões 1 a 10)")
    print("-" * 50)
    
    print("\n1. Soma de todos os elementos:")
    print(f"   soma_matriz([[1, 2], [3, 4]]) = {soma_matriz([[1, 2], [3, 4]])}")  # 10
    
    print("\n2. Maior elemento:")
    print(f"   maior_elemento([[3, 7], [2, 9], [5, 1]]) = {maior_elemento([[3, 7], [2, 9], [5, 1]])}")  # 9
    
    print("\n3. Soma da diagonal principal:")
    print(f"   soma_diagonal_principal([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) = {soma_diagonal_principal([[1, 2, 3], [4, 5, 6], [7, 8, 9]])}")  # 15
    
    print("\n4. Transposta:")
    print(f"   transposta([[1, 2, 3], [4, 5, 6]]) = {transposta([[1, 2, 3], [4, 5, 6]])}")  # [[1, 4], [2, 5], [3, 6]]
    
    print("\n5. Multiplicação por escalar:")
    print(f"   multiplicacao_escalar([[1, 2], [3, 4]], 3) = {multiplicacao_escalar([[1, 2], [3, 4]], 3)}")  # [[3, 6], [9, 12]]
    
    print("\n6. Verificar matriz identidade:")
    print(f"   eh_matriz_identidade([[1, 0, 0], [0, 1, 0], [0, 0, 1]]) = {eh_matriz_identidade([[1, 0, 0], [0, 1, 0], [0, 0, 1]])}")  # True
    print(f"   eh_matriz_identidade([[1, 0], [1, 1]]) = {eh_matriz_identidade([[1, 0], [1, 1]])}")  # False
    
    print("\n7. Soma de duas matrizes:")
    print(f"   soma_matrizes([[1, 2], [3, 4]], [[5, 6], [7, 8]]) = {soma_matrizes([[1, 2], [3, 4]], [[5, 6], [7, 8]])}")  # [[6, 8], [10, 12]]
    
    print("\n8. Contar elementos maiores que um valor:")
    print(f"   contar_maiores([[1, 5, 3], [8, 2, 7]], 4) = {contar_maiores([[1, 5, 3], [8, 2, 7]], 4)}")  # 3
    
    print("\n9. Linha com maior soma:")
    print(f"   linha_maior_soma([[1, 2, 3], [9, 0, 1], [4, 4, 4]]) = {linha_maior_soma([[1, 2, 3], [9, 0, 1], [4, 4, 4]])}")  # 1
    
    print("\n10. Média de todos os elementos:")
    print(f"    media_matriz([[2, 4], [6, 8]]) = {media_matriz([[2, 4], [6, 8]])}")  # 5.0
    
    # Testes - Questões 11 a 18 (Recursão)
    print("\n" + "-" * 50)
    print("PARTE II - RECURSÃO (Questões 11 a 18)")
    print("-" * 50)
    print("ATENÇÃO: Todas as funções abaixo NÃO utilizam laços (for/while)")
    print("-" * 50)
    
    print("\n11. Fatorial:")
    print(f"    fatorial(5) = {fatorial(5)}")  # 120
    print(f"    fatorial(0) = {fatorial(0)}")  # 1
    print(f"    fatorial(7) = {fatorial(7)}")  # 5040
    
    print("\n12. Fibonacci:")
    print(f"    fibonacci(6) = {fibonacci(6)}")  # 8
    print(f"    fibonacci(0) = {fibonacci(0)}")  # 0
    print(f"    fibonacci(1) = {fibonacci(1)}")  # 1
    print(f"    fibonacci(10) = {fibonacci(10)}")  # 55
    
    print("\n13. Soma de 1 até n:")
    print(f"    soma_ate_n(10) = {soma_ate_n(10)}")  # 55
    print(f"    soma_ate_n(5) = {soma_ate_n(5)}")  # 15
    print(f"    soma_ate_n(1) = {soma_ate_n(1)}")  # 1
    print(f"    soma_ate_n(0) = {soma_ate_n(0)}")  # 0
    
    print("\n14. Potência inteira:")
    print(f"    potencia(2, 10) = {potencia(2, 10)}")  # 1024
    print(f"    potencia(3, 4) = {potencia(3, 4)}")  # 81
    print(f"    potencia(5, 0) = {potencia(5, 0)}")  # 1
    print(f"    potencia(2, 1) = {potencia(2, 1)}")  # 2
    
    print("\n15. Contar dígitos:")
    print(f"    contar_digitos(4823) = {contar_digitos(4823)}")  # 4
    print(f"    contar_digitos(12345) = {contar_digitos(12345)}")  # 5
    print(f"    contar_digitos(7) = {contar_digitos(7)}")  # 1
    print(f"    contar_digitos(-123) = {contar_digitos(-123)}")  # 3
    
    print("\n16. Inverter string:")
    print(f"    inverter_string('python') = '{inverter_string('python')}'")  # "nohtyp"
    print(f"    inverter_string('recursão') = '{inverter_string('recursão')}'")  # "oãsrucer"
    print(f"    inverter_string('a') = '{inverter_string('a')}'")  # "a"
    print(f"    inverter_string('') = '{inverter_string('')}'")  # ""
    
    print("\n17. Verificar palíndromo:")
    print(f"    eh_palindromo('radar') = {eh_palindromo('radar')}")  # True
    print(f"    eh_palindromo('mundo') = {eh_palindromo('mundo')}")  # False
    print(f"    eh_palindromo('Reviver') = {eh_palindromo('Reviver')}")  # True (ignora maiúsculas)
    print(f"    eh_palindromo('Ame a ema') = {eh_palindromo('Ame a ema')}")  # True (com espaços)
    
    print("\n18. Soma dos dígitos:")
    print(f"    soma_digitos(1234) = {soma_digitos(1234)}")  # 10
    print(f"    soma_digitos(9876) = {soma_digitos(9876)}")  # 30
    print(f"    soma_digitos(5) = {soma_digitos(5)}")  # 5
    print(f"    soma_digitos(-123) = {soma_digitos(-123)}")  # 6
    
    print("\n" + "=" * 70)
    print("FIM DOS TESTES - TODAS AS QUESTÕES FORAM EXECUTADAS")
    print("=" * 70)
