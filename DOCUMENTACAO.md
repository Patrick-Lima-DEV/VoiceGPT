# 📖 DIO VOZ - DOCUMENTAÇÃO COMPLETA

**Aplicação de Conversação por Voz Multi-idiomas com IA Generativa**

---

## 📑 ÍNDICE

1. [Início Rápido](#início-rápido)
2. [Instalação](#instalação)
3. [Configuração](#configuração)
4. [Como Usar](#como-usar)
5. [Arquitetura](#arquitetura)
6. [Módulos](#módulos)
7. [Exemplos](#exemplos)
8. [Testes](#testes)
9. [Troubleshooting](#troubleshooting)
10. [Conceitos](#conceitos-aprendidos)

---

## 🚀 INÍCIO RÁPIDO

### 3 Passos para Começar

```bash
# 1. Instalar dependências
pip install -r requirements.txt

# 2. Configurar API key
cp .env.example .env
# Edite .env e adicione: OPENAI_API_KEY=sua_chave_aqui

# 3. Testar
python test_installation.py
```

### Próximos comandos

```bash
python examples.py       # Ver exemplos
python main.py          # Usar aplicação
```

---

## 📦 INSTALAÇÃO

### Pré-requisitos

- Python 3.8+
- Chave de API da OpenAI (obtém em https://platform.openai.com/api-keys)
- Internet (para APIs)

### Instalar Dependências

```bash
pip install -r requirements.txt
```

### Se tiver erro com PyAudio (Windows)

```bash
pip install pipwin
pipwin install pyaudio
```

### Dependências Incluídas

- openai==1.3.5 (Whisper e ChatGPT)
- python-dotenv==1.0.0 (Variáveis de ambiente)
- gtts==2.4.0 (Síntese de voz)
- pyaudio==0.2.13 (Acesso ao microfone)
- numpy==1.24.3 (Computação)
- requests==2.31.0 (HTTP)

---

## ⚙️ CONFIGURAÇÃO

### Passo 1: Copiar Template

```bash
cp .env.example .env
```

### Passo 2: Editar `.env`

Abra o arquivo `.env` e configure:

```env
# Obtenha em: https://platform.openai.com/api-keys
OPENAI_API_KEY=sk-proj-xxx...

# Idiomas (padrão: português)
DEFAULT_LANGUAGE=pt
DEFAULT_VOICE_LANGUAGE=pt

# Configurações de áudio
AUDIO_FORMAT=wav
AUDIO_SAMPLE_RATE=16000
AUDIO_CHANNELS=1
AUDIO_CHUNK_SIZE=1024

# Log
LOG_LEVEL=INFO
DEBUG_MODE=False
```

### Idiomas Suportados

| Código | Idioma |
|--------|--------|
| `pt` | Português 🇧🇷 |
| `en` | Inglês 🇺🇸 |
| `es` | Espanhol 🇪🇸 |
| `fr` | Francês 🇫🇷 |
| `de` | Alemão 🇩🇪 |
| `it` | Italiano 🇮🇹 |
| `ja` | Japonês 🇯🇵 |
| `zh` | Chinês 🇨🇳 |

---

## 💻 COMO USAR

### Modo 1: Aplicação Principal (com Microfone)

```bash
python main.py
```

**O que faz:**
1. 🎤 Grava áudio do microfone (10 segundos)
2. 📝 Transcreve com Whisper
3. 🤖 Processa com ChatGPT
4. 🔊 Sintetiza e reproduz áudio

### Modo 2: Exemplos (sem Microfone)

```bash
python examples.py
```

**Testa:**
- Processamento de texto
- Multi-idioma
- Histórico de conversa

### Modo 3: Modo Programático

```python
from main import VoiceConversationApp

# Inicializar
app = VoiceConversationApp()
app.set_language('pt')  # Português

# Executar ciclo completo
result = app.run_conversation_cycle(
    duration=10,
    system_prompt="Você é um assistente inteligente",
    auto_play=True
)

# Acessar resultado
print(f"Usuário: {result['user_input']}")
print(f"Resposta: {result['ai_response']}")
```

### Modo 4: Modo Interativo

Edite `main.py` e descomente:

```python
app.run_interactive_mode(system_prompt=system_prompt)
```

Depois execute:

```bash
python main.py
```

---

## 🏗️ ARQUITETURA

### Fluxo Completo

```
┌─────────────────┐
│    MICROFONE    │
└────────┬────────┘
         │
         ▼
┌──────────────────────────────┐
│  1. AudioRecorder            │
│  Grava áudio (WAV)           │
└────────┬─────────────────────┘
         │
         ▼
┌──────────────────────────────┐
│  2. SpeechToText (Whisper)   │
│  Áudio → Texto               │
└────────┬─────────────────────┘
         │
         ▼
┌──────────────────────────────┐
│  3. TextProcessor (ChatGPT)  │
│  Texto → Resposta            │
└────────┬─────────────────────┘
         │
         ▼
┌──────────────────────────────┐
│  4. TextToSpeech (gTTS)      │
│  Resposta → Áudio (MP3)      │
└────────┬─────────────────────┘
         │
         ▼
┌─────────────────┐
│  ALTOFALANTE    │
└─────────────────┘
```

**Tempo total:** ~20 segundos por ciclo

### Tecnologias

| Componente | Tecnologia | Função |
|-----------|-----------|--------|
| Entrada | PyAudio | Acesso ao microfone |
| Transcrição | Whisper (OpenAI) | Áudio → Texto |
| IA | ChatGPT (OpenAI) | Processamento inteligente |
| Síntese | gTTS (Google) | Texto → Áudio |
| Orquestração | Python | Fluxo completo |

---

## 📚 MÓDULOS

### `src/audio_recorder.py`

**Classe:** `AudioRecorder`

Grava áudio do microfone.

```python
from src.audio_recorder import AudioRecorder

recorder = AudioRecorder()
audio_path = recorder.record_audio(duration=10)
recorder.close()
```

**Métodos:**
- `record_audio(duration, filename)` - Grava áudio
- `close()` - Libera recursos

---

### `src/speech_to_text.py`

**Classe:** `SpeechToText`

Transcreve áudio usando Whisper.

```python
from src.speech_to_text import SpeechToText

stt = SpeechToText()
result = stt.transcribe('audio.wav', language='pt')
print(result['text'])
```

**Métodos:**
- `transcribe(audio_path, language)` - Transcreve
- `translate(audio_path, target_language)` - Transcreve e traduz

---

### `src/text_processor.py`

**Classe:** `TextProcessor`

Processa texto com ChatGPT.

```python
from src.text_processor import TextProcessor

processor = TextProcessor()
response = processor.generate_response(
    "Qual é a capital do Brasil?",
    system_prompt="Responda de forma concisa"
)
print(response)
```

**Métodos:**
- `generate_response(message, system_prompt, temperature)` - Gera resposta
- `clear_history()` - Limpa histórico
- `get_history()` - Retorna histórico

---

### `src/text_to_speech.py`

**Classe:** `TextToSpeech`

Sintetiza áudio usando gTTS.

```python
from src.text_to_speech import TextToSpeech

tts = TextToSpeech()
audio_path = tts.synthesize("Olá mundo", language='pt')
tts.play_audio(audio_path)
```

**Métodos:**
- `synthesize(text, language, filename, slow)` - Cria áudio
- `play_audio(filepath)` - Reproduz áudio

---

### `config/settings.py`

Configurações centralizadas.

```python
from config.settings import (
    OPENAI_API_KEY,
    DEFAULT_LANGUAGE,
    SUPPORTED_LANGUAGES,
    AUDIO_DIR
)
```

---

## 📖 EXEMPLOS

### Exemplo 1: Conversação com Voz

```python
from main import VoiceConversationApp

app = VoiceConversationApp()
app.set_language('pt')

result = app.run_conversation_cycle(
    duration=10,
    system_prompt="Você é um assistente amigável",
    auto_play=True
)

print(f"Entrada: {result['user_input']}")
print(f"Resposta: {result['ai_response']}")
```

### Exemplo 2: Transcrição de Áudio

```python
from src.speech_to_text import SpeechToText

stt = SpeechToText()
result = stt.transcribe('meu_audio.wav', language='pt')
print(f"Texto: {result['text']}")
```

### Exemplo 3: Síntese de Voz

```python
from src.text_to_speech import TextToSpeech

tts = TextToSpeech()
audio = tts.synthesize(
    "Olá, como você está?",
    language='pt'
)
tts.play_audio(audio)
```

### Exemplo 4: Conversa com Histórico

```python
from src.text_processor import TextProcessor

processor = TextProcessor()

# Primeira mensagem
r1 = processor.generate_response("Qual é seu nome?")

# Segunda mensagem (mantém contexto)
r2 = processor.generate_response("O que você sabe fazer?")

# Ver histórico
history = processor.get_history()
for msg in history:
    print(f"{msg['role']}: {msg['content']}")
```

### Exemplo 5: Prompts Customizados

```python
# Assistente Técnico
system_prompt = """
Você é um especialista em programação.
Forneça exemplos de código.
Seja conciso e direto.
"""

app = VoiceConversationApp()
app.run_conversation_cycle(system_prompt=system_prompt)
```

---

## 🧪 TESTES

### Teste de Instalação

Valida dependências e configuração:

```bash
python test_installation.py
```

**Verifica:**
- ✅ Imports de módulos
- ✅ Variáveis de ambiente
- ✅ TextProcessor
- ✅ TextToSpeech

### Testes Unitários

Executa testes automatizados:

```bash
python -m unittest tests.test_app
```

**Testes inclusos:**
- Limpeza de histórico
- Validação de entrada vazia
- Idiomas suportados
- Síntese com mock

### Exemplos de Uso

Testa com entrada de texto:

```bash
python examples.py
```

**Exemplos:**
1. Modo texto (ChatGPT)
2. Multi-idioma (gTTS)
3. Conversa com histórico

---

## 🆘 TROUBLESHOOTING

### Erro: "OPENAI_API_KEY não configurada"

**Solução:**
1. Obtenha chave em: https://platform.openai.com/api-keys
2. Edite `.env`
3. Configure: `OPENAI_API_KEY=sua_chave`

### Erro: "No module named 'pyaudio'"

**Solução Windows:**
```bash
pip install pipwin
pipwin install pyaudio
```

**Solução macOS:**
```bash
brew install portaudio
pip install pyaudio
```

**Solução Linux:**
```bash
sudo apt-get install portaudio19-dev
pip install pyaudio
```

### Erro: "Áudio não reproduz"

**Solução:**
- Verifique permissões de áudio do sistema
- Teste reprodução manual: `python -c "import os; os.system('powershell -c \"& {(New-Object Media.SoundPlayer \'C:\\caminho\\audio.mp3\').PlaySync()}\"')"`

### Erro: "Timeout durante transcrição"

**Solução:**
- Reduza duração: `app.run_conversation_cycle(duration=5)`
- Verifique qualidade do áudio
- Tente novamente

### Erro: "Rate limit exceeded"

**Solução:**
- Aguarde 1-2 minutos
- Reduza frequência de requisições
- Verifique limite da sua conta em https://platform.openai.com/account/billing/overview

---

## 🎓 CONCEITOS APRENDIDOS

### Integração com APIs

✓ Integração com OpenAI (Whisper e ChatGPT)
✓ Integração com Google TTS
✓ Tratamento de autenticação
✓ Gerenciamento de erros de API

### Processamento de Áudio

✓ Captura de áudio com PyAudio
✓ Manipulação de arquivos WAV
✓ Reprodução de áudio
✓ Streaming de áudio

### Programação Python

✓ Programação Orientada a Objetos
✓ Type hints
✓ Docstrings
✓ Tratamento de exceções
✓ Logging

### Arquitetura

✓ Separation of Concerns
✓ Modularidade
✓ Reutilização de código
✓ Extensibilidade

### Boas Práticas

✓ Código limpo
✓ Nomes descritivos
✓ Variáveis de ambiente
✓ Testes automatizados
✓ Documentação

---

## 📊 ESTRUTURA DE ARQUIVOS

```
dio_voz/
├── 📁 src/                       Código-fonte
│   ├── audio_recorder.py         Gravação
│   ├── speech_to_text.py         Transcrição
│   ├── text_processor.py         IA
│   ├── text_to_speech.py         Síntese
│   └── __init__.py
│
├── 📁 config/                    Configurações
│   ├── settings.py               Variáveis
│   └── __init__.py
│
├── 📁 tests/                     Testes
│   ├── test_app.py               Testes unitários
│   └── __init__.py
│
├── 📁 audio_files/               Áudios gerados
├── 📁 logs/                      Logs
│
├── 🚀 main.py                    App principal
├── 📚 examples.py                Exemplos
├── ⚙️  setup.py                  Setup
├── 🧪 test_installation.py       Teste
│
├── 📖 DOCUMENTACAO.md            Este arquivo
├── 📦 requirements.txt           Dependências
├── 🔐 .env.example               Template
└── 🚫 .gitignore                 Ignorados
```

---

## 🔧 CUSTOMIZAÇÕES COMUNS

### Mudar Idioma Padrão

Edite `.env`:
```env
DEFAULT_LANGUAGE=en
DEFAULT_VOICE_LANGUAGE=en
```

### Aumentar Duração da Gravação

```python
app.run_conversation_cycle(duration=30)  # 30 segundos
```

### Desabilitar Reprodução Automática

```python
app.run_conversation_cycle(auto_play=False)
```

### Usar Modelo GPT-4

Edite `config/settings.py`:
```python
CHAT_MODEL = 'gpt-4'
```

### Adicionar Novo Idioma

Edite `config/settings.py`:
```python
SUPPORTED_LANGUAGES = {
    'pt': 'português',
    'novo': 'novo_idioma',  # Adicionar aqui
}
```

---

## 📊 ESTATÍSTICAS

| Métrica | Valor |
|---------|-------|
| Arquivos | 26 |
| Diretórios | 5 |
| Linhas de Código | 1.500+ |
| Classes | 4 |
| Métodos | 25+ |
| Testes | 10+ |
| Idiomas | 8 |
| Documentação | 1.500+ linhas |

---

## 🔐 SEGURANÇA

✅ Chave de API em `.env` (nunca fazer commit)
✅ Sem hardcoding de credenciais
✅ Validação de entrada
✅ Tratamento seguro de erros
✅ `.gitignore` configurado

---

## 🚀 PRÓXIMOS PASSOS

### Curto Prazo (Hoje)
1. Instalar dependências
2. Configurar `.env`
3. Executar `python test_installation.py`
4. Testar `python examples.py`

### Médio Prazo (Esta Semana)
5. Executar `python main.py`
6. Explorar módulos em `src/`
7. Customizar prompts do sistema
8. Testar em diferentes idiomas

### Longo Prazo (Próximas Semanas)
9. Adicionar banco de dados
10. Criar interface web (Streamlit/Flask)
11. Implementar histórico persistente
12. Fazer deploy em cloud

---

## 📞 SUPORTE

### Documentação
- Este arquivo (DOCUMENTACAO.md)
- Comentários no código
- Docstrings em classes e métodos

### Exemplos
- `examples.py` - 3 exemplos completos
- `INICIO.txt` - Snippets prontos

### Testes
- `test_installation.py` - Diagnóstico
- `tests/test_app.py` - Testes unitários

---

## 🎓 REFERÊNCIAS

- [OpenAI API](https://platform.openai.com/docs/api-reference)
- [Whisper Guide](https://platform.openai.com/docs/guides/speech-to-text)
- [ChatGPT API](https://platform.openai.com/docs/guides/gpt)
- [gTTS Documentation](https://gtts.readthedocs.io/)
- [PyAudio Documentation](https://people.csail.mit.edu/hubert/pyaudio/)

---

## ❓ PERGUNTAS FREQUENTES

**P: Preciso de um microfone?**
R: Sim para modo principal. Mas pode testar com `python examples.py`

**P: Quanto custa?**
R: Depende do uso das APIs. Veja https://openai.com/pricing

**P: Funciona offline?**
R: Não, precisa de internet para as APIs.

**P: Posso usar outro modelo?**
R: Sim, edite `config/settings.py`

**P: Como adicionar novo idioma?**
R: Adicione em `config/settings.py`

---

## 📈 PERFORMANCE

| Operação | Tempo |
|----------|-------|
| Gravação (10s) | ~10s |
| Transcrição | ~5-10s |
| ChatGPT | ~1-3s |
| Síntese | ~1-2s |
| **Total** | **~20s** |

---

## 🎉 CONCLUSÃO

Você agora tem uma **aplicação profissional completa** que integra:

✅ Transcrição de áudio (Whisper)
✅ Inteligência Artificial (ChatGPT)
✅ Síntese de voz (gTTS)
✅ Tudo em uma arquitetura bem estruturada!

**Comece agora com:** `python test_installation.py`

---

**Desenvolvido com ❤️ para a Comunidade DIO - v1.0 - Fevereiro de 2026**

✅ **PRONTO PARA USAR!**
