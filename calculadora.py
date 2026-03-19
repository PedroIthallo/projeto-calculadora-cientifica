import math


def soma(x, y):
    """Retorna a soma de x e y."""
    return x + y


def subtracao(x, y):
    """Retorna a diferença entre x e y (x - y)."""
    return x - y


def multiplicacao(x, y):
    """Retorna o produto de x e y."""
    return x * y


def divisao(x, y):
    """Retorna a divisão de x por y. Gera ZeroDivisionError se y for zero."""
    return x / y


def potencia(base, expoente):
    """Retorna `base` elevado a `expoente`."""
    return base ** expoente


def raiz_quadrada(x):
    """Retorna a raiz quadrada de x. Gera ValueError se x < 0."""
    return math.sqrt(x)


def fatorial(n):
    """Retorna o fatorial de n. n deve ser inteiro >= 0."""
    if n < 0 or int(n) != n:
        raise ValueError("Fatorial só está definido para inteiros não negativos")
    return math.factorial(int(n))


def obter_numero(prompt):
    """Lê um número float do usuário repetindo até que a entrada seja válida."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Entrada inválida. Digite um número.")


def menu():
    print("\n=== Calculadora ===")
    print("1. Soma")
    print("2. Subtração")
    print("3. Multiplicação")
    print("4. Divisão")
    print("5. Potência")
    print("6. Raiz quadrada")
    print("7. Fatorial")
    print("0. Sair")


def main():
    while True:
        menu()
        escolha = input("Escolha uma opção: ").strip()
        if escolha == "0":
            print("Encerrando calculadora. Até logo!")
            break

        try:
            if escolha == "1":
                a = obter_numero("Primeiro número: ")
                b = obter_numero("Segundo número: ")
                resultado = soma(a, b)
            elif escolha == "2":
                a = obter_numero("Minuendo: ")
                b = obter_numero("Subtraendo: ")
                resultado = subtracao(a, b)
            elif escolha == "3":
                a = obter_numero("Primeiro fator: ")
                b = obter_numero("Segundo fator: ")
                resultado = multiplicacao(a, b)
            elif escolha == "4":
                a = obter_numero("Dividendo: ")
                b = obter_numero("Divisor: ")
                resultado = divisao(a, b)
            elif escolha == "5":
                a = obter_numero("Base: ")
                b = obter_numero("Expoente: ")
                resultado = potencia(a, b)
            elif escolha == "6":
                a = obter_numero("Número: ")
                resultado = raiz_quadrada(a)
            elif escolha == "7":
                a = obter_numero("Número inteiro não negativo: ")
                resultado = fatorial(a)
            else:
                print("Opção inválida")
                continue

            print(f"Resultado: {resultado}")
        except ZeroDivisionError:
            print("Erro: divisão por zero.")
        except ValueError as ve:
            print(f"Erro: {ve}")
        except Exception as e:
            print(f"Ocorreu um erro inesperado: {e}")


if __name__ == "__main__":
    main()
