# 🎤 DIO Voz - Conversação por Voz Multi-idiomas com IA

Uma aplicação inteligente que permite conversação em tempo real usando voz, integrando Whisper (transcrição), ChatGPT (inteligência artificial) e gTTS (síntese de voz).

![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-Active-brightgreen)

## ✨ Características

- 🎤 **Conversação por voz** - Fale e receba respostas faladas
- 🌍 **Multi-idioma** - Suporte a 8 idiomas (português, inglês, espanhol, francês, alemão, italiano, japonês, chinês)
- 🤖 **IA Generativa** - Powered by ChatGPT
- 💬 **Histórico de conversa** - Mantém contexto entre mensagens
- 🎙️ **Reprodução automática** - Windows, macOS e Linux
- 📝 **Totalmente documentado** - Código limpo com docstrings
- ✅ **Testes inclusos** - Testes unitários prontos

## 🚀 Início Rápido

### 1. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/dio_voz.git
cd dio_voz
```

### 2. Instalar dependências

```bash
pip install -r requirements.txt
```

### 3. Configurar API Key

```bash
cp .env.example .env
```

Edite `.env` e adicione sua chave de API OpenAI:
```env
OPENAI_API_KEY=sk-proj-xxx...
```

Obtenha em: https://platform.openai.com/api-keys

### 4. Testar instalação

```bash
python test_installation.py
```

### 5. Usar a aplicação

```bash
# Com microfone
python main.py

# Exemplos com texto (sem microfone)
python examples.py
```

## 📦 Tecnologias

- **Whisper (OpenAI)** - Transcrição de áudio
- **ChatGPT (OpenAI)** - Processamento de linguagem natural
- **gTTS (Google)** - Síntese de voz
- **Python 3.8+** - Orquestração

## 📁 Estrutura do Projeto

```
dio_voz/
├── src/                          # Módulos principais
│   ├── audio_recorder.py        # Gravação de áudio
│   ├── speech_to_text.py        # Transcrição (Whisper)
│   ├── text_processor.py        # Processamento (ChatGPT)
│   └── text_to_speech.py        # Síntese (gTTS)
│
├── config/                       # Configurações
│   └── settings.py              # Variáveis de ambiente
│
├── tests/                        # Testes automatizados
│   └── test_app.py              # Testes unitários
│
├── main.py                       # Aplicação principal
├── examples.py                   # Exemplos de uso
├── test_installation.py          # Teste de instalação
│
├── DOCUMENTACAO.md               # Documentação completa
├── SEGURANCA.md                  # Segurança e credenciais
├── CONTRIBUTING.md               # Guia de contribuição
├── CHANGELOG.md                  # Histórico de versões
├── requirements.txt              # Dependências
├── .env.example                  # Template de ambiente
└── README.md                     # Este arquivo
```

## 💻 Exemplos de Uso

### Modo Principal (com microfone)

```bash
python main.py
```

### Modo Exemplos (sem microfone)

```bash
python examples.py
```

### Código Python

```python
from main import VoiceConversationApp

# Inicializar
app = VoiceConversationApp()
app.set_language('pt')

# Executar conversação
result = app.run_conversation_cycle(
    duration=10,
    system_prompt="Você é um assistente inteligente",
    auto_play=True
)

print(f"Entrada: {result['user_input']}")
print(f"Resposta: {result['ai_response']}")
```

## 🧪 Testes

### Teste de Instalação

```bash
python test_installation.py
```

### Testes Unitários

```bash
python -m unittest tests.test_app
```

## 📚 Documentação

Consulte [DOCUMENTACAO.md](DOCUMENTACAO.md) para documentação completa com:
- Guia de instalação
- Exemplos avançados
- API completa
- Troubleshooting
- Conceitos aprendidos

## 🌍 Idiomas Suportados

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

## ⚙️ Configuração

Edite `.env` para customizar:

```env
# Obtenha em: https://platform.openai.com/api-keys
OPENAI_API_KEY=sua_chave_aqui

# Idioma padrão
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

## 🔐 Segurança

Este projeto implementa o padrão **OPÇÃO 3** para gerenciamento seguro de credenciais:

- ✅ Chave de API em `.env.local` (nunca é commitado no Git)
- ✅ Arquivo `.env.example` como template público
- ✅ Arquivo `.gitignore` configurado para excluir `.env*`
- ✅ Sem hardcoding de credenciais no código
- ✅ Validação de entrada e saída

**Importante:** Consulte [SEGURANCA.md](SEGURANCA.md) para detalhes completos sobre:
- Como configurar `.env.local` localmente
- Por que credenciais não são commitadas
- Instruções para contribuidores
- Uso com GitHub Actions (Secrets)

## 🆘 Troubleshooting

### Erro: "OPENAI_API_KEY não configurada"

Configure em `.env` com sua chave da OpenAI.

### Erro: "No module named 'pyaudio'" (Windows)

```bash
pip install pipwin
pipwin install pyaudio
```

### Erro: "Áudio não reproduz"

Verifique permissões de áudio do sistema operacional.

Veja mais em [DOCUMENTACAO.md](DOCUMENTACAO.md#troubleshooting)

## 📊 Fluxo da Aplicação

```
🎤 Microfone
    ↓
[AudioRecorder] - Grava áudio
    ↓
[SpeechToText] - Whisper converte áudio → texto
    ↓
[TextProcessor] - ChatGPT processa texto → resposta
    ↓
[TextToSpeech] - gTTS converte resposta → áudio
    ↓
🔊 Alto-falante - Reproduz resposta
```

**Tempo total:** ~20 segundos por ciclo

## 🎓 Conceitos Aprendidos

✓ Integração com APIs externas (OpenAI, Google)
✓ Processamento de áudio em Python
✓ Programação Orientada a Objetos
✓ Arquitetura de Software (Separation of Concerns)
✓ Testes Automatizados (unittest)
✓ Boas Práticas de Código Python
✓ Documentação Profissional

## 📈 Performance

| Operação | Tempo |
|----------|-------|
| Gravação (10s) | ~10s |
| Transcrição | ~5-10s |
| ChatGPT | ~1-3s |
| Síntese | ~1-2s |
| **Total por ciclo** | **~20s** |

## 🚀 Possíveis Evoluções

- [ ] Interface web (Streamlit/Flask)
- [ ] Aplicativo mobile
- [ ] Banco de dados para histórico
- [ ] Detecção automática de idioma
- [ ] Streaming de áudio em tempo real
- [ ] Deploy em cloud (AWS/GCP/Azure)

## 📝 Licença

Este projeto é fornecido como exemplo educacional.

## 👨‍💻 Autor

Desenvolvido como desafio da **DIO** - Digital Innovation One

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se livre para:
- Reportar bugs
- Sugerir melhorias
- Fazer pull requests

## 📞 Referências

- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Whisper Guide](https://platform.openai.com/docs/guides/speech-to-text)
- [ChatGPT API](https://platform.openai.com/docs/guides/gpt)
- [gTTS Documentation](https://gtts.readthedocs.io/)

## ⭐ Se Gostou

Se este projeto foi útil, considere deixar uma ⭐ no GitHub!

---

**Desenvolvido Por Patrick Lima para a Comunidade de Tecnologia**

*Versão 1.0 - Fevereiro de 2026*
