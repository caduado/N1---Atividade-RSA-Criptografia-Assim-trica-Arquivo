from socket import *
from encryption.cifra_de_cesar import encriptar, decriptar
from encryption.diffie_hellman import (
    public_key,
    shared_secret,
    generate_private_key,
    derive_shift,
)


def realizar_handshake(sock):
    print("Aguardando parâmetros do servidor...\n")

    # Receber parâmetros do servidor
    dados = sock.recv(65000).decode("utf-8")
    p_str, g_str, pub_servidor_str = dados.split("|")

    p = int(p_str)
    g = int(g_str)
    pub_servidor = int(pub_servidor_str)

    # Gerar chave privada do cliente
    priv_cliente = generate_private_key(p)

    # Gerar chave pública do cliente
    pub_cliente = public_key(g, priv_cliente, p)

    # Enviar chave pública ao servidor
    sock.send(str(pub_cliente).encode("utf-8"))

    # Calcular segredo compartilhado
    segredo = shared_secret(pub_servidor, priv_cliente, p)

    # Gerar deslocamento
    deslocamento = derive_shift(segredo)

    print("Handshake concluído com sucesso!")
    print(f"Segredo compartilhado: {segredo}")
    print(f"Shift derivado: {deslocamento}\n")

    return deslocamento


# ================= CLIENTE =================

serverName = "localhost"
serverPort = 1300

clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort))

shift = realizar_handshake(clientSocket)

while True:
    mensagem = input("Digite uma mensagem (ou 'exit' para sair): ")

    if mensagem.lower() == "exit":
        clientSocket.send("exit".encode("utf-8"))
        break

    mensagem_criptografada = encriptar(mensagem, shift)
    clientSocket.send(mensagem_criptografada.encode("utf-8"))

    resposta = clientSocket.recv(65000).decode("utf-8")
    resposta_decifrada = decriptar(resposta, shift)

    print(f"Resposta criptografada: {resposta}")
    print(f"Resposta decifrada: {resposta_decifrada}\n")

clientSocket.close()