import random

# algoritmo de euclides
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


# inverso modular
def mod_inverse(e, phi):
    for d in range(3, phi):
        if (d * e) % phi == 1:
            return d
    return None


# geração de chaves RSA
def gerar_chaves(p, q):

    n = p * q
    phi = (p - 1) * (q - 1)

    e = 65537

    while gcd(e, phi) != 1:
        e = random.randrange(2, phi)

    d = mod_inverse(e, phi)

    return (e, n), (d, n)


# criptografia
def rsa_encrypt(mensagem, chave):

    e, n = chave
    return pow(mensagem, e, n)


# descriptografia
def rsa_decrypt(mensagem, chave):

    d, n = chave
    return pow(mensagem, d, n)