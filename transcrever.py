import openai

# 1) Carrega sua chave da OpenAI
# (garanta que OPENAI_API_KEY está definida no seu ambiente)
openai.api_key = openai.api_key or ""


def transcrever_audio(caminho_arquivo: str) -> str:
    """
    Transcreve um arquivo de áudio usando o modelo Whisper
    """

    # Abre o arquivo de áudio
    with open(caminho_arquivo, "rb") as f:
        # Faz a chamada para a API
        resposta = openai.audio.transcriptions.create(
            model="whisper-1",
            file=f
        )

    # Retorna o texto transcrito
    return resposta["text"]


if __name__ == "__main__":
    arquivo_audio = "audio/exemplo.mp3"
    texto = transcrever_audio(arquivo_audio)

    print("📌 Transcrição:")
    print(texto)
