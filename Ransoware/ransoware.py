
from cryptography.fernet import Fernet
import os


def gerar_chave():
    chave = Fernet.generate_key()

    with open("chave.key", "wb") as arquivo:
        arquivo.write(chave)

    return chave


def carregar_chave():
    with open("chave.key", "rb") as arquivo:
        return arquivo.read()


def encontrar_arquivos(diretorio):
    arquivos = []

    for raiz, _, nomes in os.walk(diretorio):
        for nome in nomes:
            caminho = os.path.join(raiz, nome)

            if nome.endswith(".encrypted"):
                continue

            arquivos.append(caminho)

    return arquivos


def criptografar_arquivo(nome_arquivo, chave):
    f = Fernet(chave)

    with open(nome_arquivo, "rb") as arquivo:
        dados = arquivo.read()

    dados_criptografados = f.encrypt(dados)

    destino = nome_arquivo + ".encrypted"

    with open(destino, "wb") as arquivo:
        arquivo.write(dados_criptografados)

    print(f"Criptografado: {nome_arquivo}")


def main():
    diretorio = "test_files"

    if not os.path.isdir(diretorio):
        print("Diretório não encontrado.")
        return

    if not os.path.exists("chave.key"):
        gerar_chave()

    chave = carregar_chave()

    arquivos = encontrar_arquivos(diretorio)

    for arquivo in arquivos:
        criptografar_arquivo(arquivo, chave)


if __name__ == "__main__":
    main()
