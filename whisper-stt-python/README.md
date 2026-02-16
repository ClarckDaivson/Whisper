# Whisper Speech-to-Text em Python

Projeto simples para reconhecimento de fala (Speech-to-Text) usando Whisper (OpenAI).

## Requisitos
- Python 3.8+
- Chave de API da OpenAI

## Instalação
```bash
pip install openai
```

## Configuração
Linux/macOS:
```bash
export OPENAI_API_KEY="sua_chave_aqui"
```

Windows:
```powershell
setx OPENAI_API_KEY "sua_chave_aqui"
```

## Uso
Coloque um arquivo de áudio em `audio/` e execute:
```bash
python transcrever.py
```

## Formatos suportados
mp3, wav, m4a, ogg
