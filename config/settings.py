"""
Configurações da aplicação de conversação por voz
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Carrega variáveis do arquivo .env.local (local, não commitado) ou .env (template)
env_path = Path(__file__).parent.parent / '.env.local'
if not env_path.exists():
    env_path = Path(__file__).parent.parent / '.env'

load_dotenv(dotenv_path=env_path)

# Configurações de API
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
DEFAULT_LANGUAGE = os.getenv('DEFAULT_LANGUAGE', 'pt')
DEFAULT_VOICE_LANGUAGE = os.getenv('DEFAULT_VOICE_LANGUAGE', 'pt')

# Configurações de Áudio
AUDIO_FORMAT = os.getenv('AUDIO_FORMAT', 'wav')
AUDIO_SAMPLE_RATE = int(os.getenv('AUDIO_SAMPLE_RATE', 16000))
AUDIO_CHANNELS = int(os.getenv('AUDIO_CHANNELS', 1))
AUDIO_CHUNK_SIZE = int(os.getenv('AUDIO_CHUNK_SIZE', 1024))

# Configurações de Log
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
DEBUG_MODE = os.getenv('DEBUG_MODE', 'False').lower() == 'true'

# Diretórios
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIO_DIR = os.path.join(BASE_DIR, 'audio_files')
LOGS_DIR = os.path.join(BASE_DIR, 'logs')

# Criar diretórios se não existirem
os.makedirs(AUDIO_DIR, exist_ok=True)
os.makedirs(LOGS_DIR, exist_ok=True)

# Idiomas suportados
SUPPORTED_LANGUAGES = {
    'pt': 'português',
    'en': 'inglês',
    'es': 'espanhol',
    'fr': 'francês',
    'de': 'alemão',
    'it': 'italiano',
    'ja': 'japonês',
    'zh': 'chinês',
}

# Modelos OpenAI
WHISPER_MODEL = 'whisper-1'
CHAT_MODEL = 'gpt-3.5-turbo'
