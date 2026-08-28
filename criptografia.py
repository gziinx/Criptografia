from cryptography.fernet import Fernet

chave = Fernet.generate_key()
print(chave)

cifra = Fernet(chave)
dados = """
    Cliente: gu
    CPF: 213213213 
"""

dados_cifrados = cifra.encrypt(dados.encode())

print(f"Dados cifrados:\n{dados_cifrados}")

dados_recuperados = cifra.decrypt(dados_cifrados)

print(f"Dados recuperados:\n{dados_recuperados.decode()}")