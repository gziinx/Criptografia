
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

chave_privada = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

chave_publica = chave_privada.public_key()

dados = "Contrato confidencial: R$ 800"

dados_cifrados = chave_publica.encrypt(
    dados.encode(),
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

dados_recuperados = chave_privada.decrypt(
    dados_cifrados,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

print(dados_recuperados.decode())
