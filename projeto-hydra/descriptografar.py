from cryptography.fernet import Fernet

# 1. Lê a chave salva em "chave.key"
chave = open("chave.key", "rb").read()

# 2. Lê o arquivo criptografado
criptografado = open("arquivos_alvo/relatorio.txt", "rb").read()

# 3. Descriptografa e restaura o arquivo original
original = Fernet(chave).decrypt(criptografado)
open("arquivos_alvo/relatorio.txt", "wb").write(original)

print("Arquivo restaurado com sucesso!")
