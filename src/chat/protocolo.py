
# Codificar -> Recebe um texto e transforma em bytes
def codificar(text: str) -> bytes:
    if "\n" in text:
        raise ValueError("Mensagem invalida: \\n - identificado")
    return text.encode("utf-8") + b"\n"

# Decodifica -> Rebece os bytes e transforma em texto
def decodificar(buffer: bytes) -> tuple[list[str], bytes]:
    # Primeiro achamos o \n
    mensagens_byte = buffer.split(b'\n')
    # Teoricamente, agora separamos possivel resultado = ['byte1', 'byte2', 'byte3'...]
    mensagens = [mensagem.decode("utf-8") for mensagem in mensagens_byte[:-1]]
    resto = mensagens_byte[-1]
    return mensagens, resto