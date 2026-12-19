
from cryptography.fernet import Fernet, InvalidToken
import os


def carregar_chave():
    with open("chave.key", "rb") as arquivo:
        return arquivo.read()


def encontrar_arquivos(diretorio):
    arquivos = []

    for raiz, _, nomes in os.walk(diretorio):
        for nome in nomes:
            if nome.endswith(".encrypted"):
                arquivos.append(os.path.join(raiz, nome))

    return arquivos


def descriptografar_arquivo(nome_arquivo, chave):
    f = Fernet(chave)

    try:
        with open(nome_arquivo, "rb") as arquivo:
            dados = arquivo.read()

        dados_originais = f.decrypt(dados)

        destino = nome_arquivo.removesuffix(".encrypted") + ".restored"

        with open(destino, "wb") as arquivo:
            arquivo.write(dados_originais)

        print(f"Recuperado: {destino}")

    except InvalidToken:
        print(f"Falha na descriptografia: {nome_arquivo}")


def main():
    diretorio = "test_files"

    if not os.path.isdir(diretorio):
        print("Diretório não encontrado.")
        return

    if not os.path.exists("chave.key"):
        print("Chave não encontrada.")
        return

    chave = carregar_chave()

    arquivos = encontrar_arquivos(diretorio)

    for arquivo in arquivos:
        descriptografar_arquivo(arquivo, chave)


if __name__ == "__main__":
    main()
