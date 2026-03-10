import time

def primo_fast(n):
    inicio = time.time()

    if n <= 1:
        return False

    i = 2
    while i * i <= n:
        if n % i == 0:
            fim = time.time()
            print(f"{n} não é primo!")
            print(f"Tempo de execução: {fim - inicio:.6f} segundos")
            return False
        i += 1

    fim = time.time()
    print(f"{n} é primo!")
    print(f"Tempo de execução: {fim - inicio:.6f} segundos")
    return True


def primo_slow(n):
    inicio = time.time()

    cont = 0
    i = 2

    while i < n:
        if n % i == 0:
            cont += 1
        i += 1

    fim = time.time()

    if cont == 0:
        print(f"{n} é primo!")
    else:
        print(f"{n} não é primo!")

    print(f"Tempo de execução: {fim - inicio:.6f} segundos")

    return cont == 0