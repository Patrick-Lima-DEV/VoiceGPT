"""
Módulo para conversão de fala em texto usando Whisper
"""
import os
from openai import OpenAI
from config.settings import OPENAI_API_KEY, WHISPER_MODEL


class SpeechToText:
    """Classe para converter áudio em texto usando Whisper"""
    
    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY)
        self.model = WHISPER_MODEL
    
    def transcribe(self, audio_path, language=None):
        """
        Transcreve áudio para texto
        
        Args:
            audio_path (str): Caminho do arquivo de áudio
            language (str): Código do idioma (opcional)
        
        Returns:
            dict: Dicionário com 'text' (texto transcrito) e 'language' (idioma detectado)
        """
        if not os.path.exists(audio_path):
            print(f"❌ Arquivo de áudio não encontrado: {audio_path}")
            return None
        
        try:
            print(f"🎵 Transcrevendo áudio...")
            
            with open(audio_path, 'rb') as audio_file:
                if language:
                    transcript = self.client.audio.transcriptions.create(
                        model=self.model,
                        file=audio_file,
                        language=language
                    )
                else:
                    transcript = self.client.audio.transcriptions.create(
                        model=self.model,
                        file=audio_file
                    )
            
            result = {
                'text': transcript.text,
                'language': language or 'detectado automaticamente'
            }
            
            print(f"✅ Transcrição concluída:")
            print(f"   Texto: {result['text']}")
            print(f"   Idioma: {result['language']}")
            
            return result
            
        except Exception as e:
            print(f"❌ Erro ao transcrever áudio: {e}")
            return None
    
    def translate(self, audio_path, target_language='en'):
        """
        Transcreve e traduz áudio para o idioma alvo
        
        Args:
            audio_path (str): Caminho do arquivo de áudio
            target_language (str): Código do idioma alvo
        
        Returns:
            dict: Dicionário com 'text' (tradução) e 'language'
        """
        if not os.path.exists(audio_path):
            print(f"❌ Arquivo de áudio não encontrado: {audio_path}")
            return None
        
        try:
            print(f"🌍 Transcrevendo e traduzindo para {target_language}...")
            
            with open(audio_path, 'rb') as audio_file:
                transcript = self.client.audio.translations.create(
                    model=self.model,
                    file=audio_file
                )
            
            result = {
                'text': transcript.text,
                'language': target_language
            }
            
            print(f"✅ Tradução concluída:")
            print(f"   Texto: {result['text']}")
            
            return result
            
        except Exception as e:
            print(f"❌ Erro ao traduzir áudio: {e}")
            return None
