"""
Módulo para conversão de texto em fala usando gTTS
"""
import os
from datetime import datetime
from gtts import gTTS
from config.settings import AUDIO_DIR


class TextToSpeech:
    """Classe para converter texto em áudio usando Google Text-to-Speech"""
    
    def __init__(self):
        self.audio_dir = AUDIO_DIR
    
    def synthesize(self, text, language='pt', filename=None, slow=False):
        """
        Sintetiza texto em áudio
        
        Args:
            text (str): Texto a ser convertido em áudio
            language (str): Código do idioma (padrão: português)
            filename (str): Nome do arquivo de saída (opcional)
            slow (bool): Se True, fala mais lentamente
        
        Returns:
            str: Caminho do arquivo de áudio gerado
        """
        if not text or len(text.strip()) == 0:
            print("❌ Texto vazio não pode ser sintetizado")
            return None
        
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"response_{timestamp}.mp3"
        
        filepath = os.path.join(self.audio_dir, filename)
        
        try:
            print(f"🎙️ Sintetizando texto em áudio ({language})...")
            
            # Cria objeto gTTS
            tts = gTTS(text=text, lang=language, slow=slow)
            
            # Salva o arquivo
            tts.save(filepath)
            
            print(f"✅ Áudio sintetizado com sucesso: {filepath}")
            return filepath
            
        except Exception as e:
            print(f"❌ Erro ao sintetizar áudio: {e}")
            return None
    
    def play_audio(self, filepath):
        """
        Reproduz o arquivo de áudio
        
        Args:
            filepath (str): Caminho do arquivo de áudio
        """
        if not os.path.exists(filepath):
            print(f"❌ Arquivo de áudio não encontrado: {filepath}")
            return False
        
        try:
            import platform
            system = platform.system()
            
            if system == 'Darwin':  # macOS
                os.system(f'afplay "{filepath}"')
            elif system == 'Windows':
                os.system(f'powershell -c "& {{(New-Object Media.SoundPlayer \'{filepath}\').PlaySync()}}"')
            elif system == 'Linux':
                os.system(f'aplay "{filepath}"')
            
            print(f"🔊 Reproduzindo áudio...")
            return True
            
        except Exception as e:
            print(f"❌ Erro ao reproduzir áudio: {e}")
            return False
