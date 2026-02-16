🎙️ Reconhecimento de Fala com Whisper (Python)

Este projeto demonstra como implementar Speech-to-Text (Reconhecimento de Fala) em Python utilizando o modelo Whisper, da OpenAI.

A aplicação envia um arquivo de áudio para a API da OpenAI e retorna o texto transcrito de forma precisa, suportando múltiplos idiomas.

🚀 Funcionalidades

✅ Transcrição de áudio para texto (Speech-to-Text)

🌍 Suporte a múltiplos idiomas

🧠 Utiliza o modelo Whisper (whisper-1)

🐍 Implementação simples em Python

📂 Estrutura pronta para versionamento no GitHub

🛠️ Tecnologias Utilizadas

Python 3.8+

OpenAI API (Whisper)

Biblioteca openai

(Opcional) pydub para manipulação de áudio

📦 Instalação
1️⃣ Clone o repositório
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio

2️⃣ (Opcional) Crie um ambiente virtual
python -m venv venv
source venv/bin/activate   # Linux/macOS
venv\Scripts\activate      # Windows

3️⃣ Instale as dependências
pip install openai


Opcional (para manipular áudio):

pip install pydub

🔑 Configuração da API Key

Defina a variável de ambiente OPENAI_API_KEY com sua chave da OpenAI.

Linux / macOS
export OPENAI_API_KEY="sua_chave_aqui"

Windows (PowerShell)
setx OPENAI_API_KEY "sua_chave_aqui"

📂 Estrutura do Projeto
meu-whisper/
├── audio/
│   └── exemplo.mp3
├── .gitignore
├── README.md
└── transcrever.py

🧠 Código Principal (transcrever.py)
import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def transcrever_audio(caminho_arquivo: str) -> str:
    """
    Transcreve um arquivo de áudio usando o modelo Whisper
    """
    with open(caminho_arquivo, "rb") as f:
        resposta = openai.audio.transcriptions.create(
            model="whisper-1",
            file=f
        )
    return resposta["text"]


if __name__ == "__main__":
    arquivo_audio = "audio/exemplo.mp3"
    print("📌 Transcrição:")
    print(transcrever_audio(arquivo_audio))

▶️ Como Executar

Coloque um arquivo de áudio dentro da pasta audio/

Exemplo: audio/exemplo.mp3

Execute o script:

python transcrever.py

📁 Arquivo .gitignore
.env
*.pyc
__pycache__/
audio/*.mp3
audio/*.wav

📌 Formatos de Áudio Suportados

MP3

WAV

M4A

OGG

FLAC

🔮 Possíveis Evoluções

🎙️ Captura de áudio via microfone

🌐 API REST com FastAPI

🖥 Interface Web (Streamlit)

🔊 Integração com Text-to-Speech (gTTS)

🌍 Tradução automática de áudio

📄 Licença

Este projeto é livre para uso educacional e experimental.
