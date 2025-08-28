import random
from typing import Tuple

def cifra_simetrica(texto: str, chave: str) -> bytes:
    """Realiza criptografia simétrica usando XOR repetido."""
    texto_bytes = texto.encode("utf-8")
    chave_bytes = chave.encode("utf-8")
    return bytes(
        byte ^ chave_bytes[i % len(chave_bytes)]
        for i, byte in enumerate(texto_bytes)
    )

def decifra_simetrica(cifra_bytes: bytes, chave: str) -> str:
    """Decifra texto criptografado com cifra_simetrica."""
    chave_bytes = chave.encode("utf-8")
    return bytes(
        byte ^ chave_bytes[i % len(chave_bytes)]
        for i, byte in enumerate(cifra_bytes)
    ).decode("utf-8")

def mdc(numero1: int, numero2: int) -> int:
    """Máximo divisor comum (algoritmo de Euclides)."""
    while numero2:
        numero1, numero2 = numero2, numero1 % numero2
    return numero1

def mdc_estendido(numero1: int, numero2: int) -> Tuple[int, int, int]:
    """Algoritmo estendido de Euclides."""
    if numero2 == 0:
        return numero1, 1, 0
    gcd, x1, y1 = mdc_estendido(numero2, numero1 % numero2)
    x = y1
    y = x1 - (numero1 // numero2) * y1
    return gcd, x, y

def inverso_modular(numero: int, modulo: int) -> int:
    """Calcula o inverso modular de numero mod modulo."""
    gcd, x, _ = mdc_estendido(numero, modulo)
    if gcd != 1:
        raise ValueError(f"Não existe inverso modular para {numero} mod {modulo}")
    return x % modulo

def eh_primo(numero: int, iteracoes: int = 5) -> bool:
    """Teste probabilístico de primalidade (Miller-Rabin)."""
    if numero <= 1:
        return False
    if numero <= 3:
        return True
    if numero % 2 == 0:
        return False
    d = numero - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for _ in range(iteracoes):
        base = random.randrange(2, numero - 1)
        x = pow(base, d, numero)
        if x == 1 or x == numero - 1:
            continue
        for _ in range(s - 1):
            x = pow(x, 2, numero)
            if x == numero - 1:
                break
        else:
            return False
    return True

def gera_primo(bits: int = 16) -> int:
    """Gera um número primo de tamanho especificado em bits."""
    assert bits >= 2, "O tamanho em bits deve ser pelo menos 2"
    while True:
        candidato = random.getrandbits(bits) | (1 << (bits - 1)) | 1
        if eh_primo(candidato):
            return candidato

def gera_chaves_rsa(bits: int = 64) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    """Gera um par de chaves RSA (pública e privada)."""
    primo1 = gera_primo(bits // 2)
    primo2 = gera_primo(bits // 2)
    while primo2 == primo1:
        primo2 = gera_primo(bits // 2)
    modulo = primo1 * primo2
    totiente = (primo1 - 1) * (primo2 - 1)
    expoente_publico = 65537
    while mdc(expoente_publico, totiente) != 1:
        expoente_publico = random.randrange(3, totiente - 1, 2)
    expoente_privado = inverso_modular(expoente_publico, totiente)
    return (modulo, expoente_publico), (modulo, expoente_privado)

def cifra_rsa(mensagem: int, chave_publica: Tuple[int, int]) -> int:
    """Criptografa um inteiro usando chave pública RSA."""
    modulo, expoente_publico = chave_publica
    if mensagem >= modulo:
        raise ValueError("O inteiro da mensagem deve ser menor que o módulo.")
    return pow(mensagem, expoente_publico, modulo)

def decifra_rsa(cifra: int, chave_privada: Tuple[int, int]) -> int:
    """Decifra um inteiro usando chave privada RSA."""
    modulo, expoente_privado = chave_privada
    return pow(cifra, expoente_privado, modulo)

def texto_para_int(texto: str) -> int:
    """Converte texto para inteiro."""
    return int.from_bytes(texto.encode("utf-8"), byteorder="big")

def int_para_texto(numero: int) -> str:
    """Converte inteiro para texto."""
    comprimento = (numero.bit_length() + 7) // 8
    return numero.to_bytes(comprimento, byteorder="big").decode("utf-8")

def main() -> None:
    texto = input("Digite o texto para criptografar: ")
    chave_simetrica = input("Digite a chave simétrica: ")
    cifra = cifra_simetrica(texto, chave_simetrica)
    print("\n== Criptografia Simétrica ==")
    print(f"Texto cifrado (hex): {cifra.hex()}")
    texto_decifrado = decifra_simetrica(cifra, chave_simetrica)
    print(f"Texto decifrado: {texto_decifrado}")

    print("\n== Criptografia Assimétrica (RSA) ==")
    print("Gerando chaves RSA...")
    chave_publica, chave_privada = gera_chaves_rsa(bits=64)
    print(f"Chave pública (n, e): {chave_publica}")
    print(f"Chave privada (n, d): {chave_privada}")
    mensagem_int = texto_para_int(texto)
    if mensagem_int >= chave_publica[0]:
        raise ValueError(
            "Mensagem muito grande para o tamanho da chave escolhida; aumente os bits da chave ou diminua a mensagem."
        )
    cifra_int = cifra_rsa(mensagem_int, chave_publica)
    print(f"Texto cifrado (inteiro): {cifra_int}")
    decifrado_int = decifra_rsa(cifra_int, chave_privada)
    texto_decifrado_rsa = int_para_texto(decifrado_int)
    print(f"Texto decifrado: {texto_decifrado_rsa}")

if __name__ == "__main__":
    main()