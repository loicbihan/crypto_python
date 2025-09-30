from hashgestion import HashGestion
from aesgestion import Aesgestion


monEmpreinte = HashGestion()
resStrHash = monEmpreinte.calculate_sha256("loic")
print(f"Sha256 : {resStrHash}")
res2 = monEmpreinte.calculate_file_sha256("img.jpg")
print(f"Sha256 : {res2}")

Empreinte = AesGestion()
GenKey = generate_aes_key()

print(f"Sha256 : {resStrHash}")
res2 = monEmpreinte.calculate_file_sha256("img.jpg")
print(f"Sha256 : {res2}")

