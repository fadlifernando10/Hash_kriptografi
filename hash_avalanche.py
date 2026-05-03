# nomer 6
import hashlib

def hitung_avalanche(m1: str, m2: str):
    # hash SHA-256
    h1 = hashlib.sha256(m1.encode()).digest()
    h2 = hashlib.sha256(m2.encode()).digest()

    # hitung jumlah bit yang berbeda
    diff_bits = 0
    for b1, b2 in zip(h1, h2):
        xor = b1 ^ b2
        diff_bits += bin(xor).count("1")

    # hitung persentase
    persen = (diff_bits / 256) * 100

    # tampilkan hasil
    print(f'Input 1: "{m1}"')
    print(f'Input 2: "{m2}"')
    print(f'Hash 1 : {h1.hex()}')
    print(f'Hash 2 : {h2.hex()}')
    print(f'Bit berbeda: {diff_bits} dari 256')
    print(f'Persentase : {persen:.2f}%')
    print("-" * 50)


# uji sesuai soal
hitung_avalanche("kriptografi", "Kriptografi")
hitung_avalanche("2024", "2025")
hitung_avalanche("", " ")
