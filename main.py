"""
Aplicação Principal - Conversação por Voz Multi-idiomas
Orquestra o fluxo completo de gravação, transcrição, processamento e síntese
"""
import os
from src.audio_recorder import AudioRecorder
from src.speech_to_text import SpeechToText
from src.text_processor import TextProcessor
from src.text_to_speech import TextToSpeech
from config.settings import DEFAULT_LANGUAGE, SUPPORTED_LANGUAGES


class VoiceConversationApp:
    """Aplicação de conversação por voz"""
    
    def __init__(self):
        self.recorder = AudioRecorder()
        self.speech_to_text = SpeechToText()
        self.text_processor = TextProcessor()
        self.text_to_speech = TextToSpeech()
        self.language = DEFAULT_LANGUAGE
    
    def set_language(self, language_code):
        """Define o idioma da aplicação"""
        if language_code in SUPPORTED_LANGUAGES:
            self.language = language_code
            print(f"✅ Idioma alterado para: {SUPPORTED_LANGUAGES[language_code]}")
        else:
            print(f"❌ Idioma não suportado: {language_code}")
    
    def run_conversation_cycle(self, duration=10, system_prompt=None, auto_play=True):
        """
        Executa um ciclo completo de conversação
        
        Args:
            duration (int): Duração máxima da gravação em segundos
            system_prompt (str): Prompt do sistema para o ChatGPT
            auto_play (bool): Reproduz automaticamente a resposta
        
        Returns:
            dict: Resultado contendo texto, resposta e caminho de áudio
        """
        print("\n" + "="*60)
        print("🎤 INICIANDO CICLO DE CONVERSAÇÃO")
        print("="*60 + "\n")
        
        # 1. Gravação de Áudio
        audio_path = self.recorder.record_audio(duration=duration)
        if not audio_path:
            return None
        
        # 2. Transcrição (Speech-to-Text)
        transcription = self.speech_to_text.transcribe(audio_path, self.language)
        if not transcription:
            return None
        
        user_text = transcription['text']
        
        # 3. Processamento com ChatGPT
        response_text = self.text_processor.generate_response(
            user_text,
            system_prompt=system_prompt
        )
        if not response_text:
            return None
        
        # 4. Síntese de Fala (Text-to-Speech)
        audio_response_path = self.text_to_speech.synthesize(
            response_text,
            language=self.language
        )
        if not audio_response_path:
            return None
        
        # 5. Reprodução do Áudio (opcional)
        if auto_play:
            self.text_to_speech.play_audio(audio_response_path)
        
        print("\n" + "="*60)
        print("✅ CICLO DE CONVERSAÇÃO CONCLUÍDO")
        print("="*60 + "\n")
        
        return {
            'user_input': user_text,
            'ai_response': response_text,
            'audio_input': audio_path,
            'audio_response': audio_response_path,
            'language': SUPPORTED_LANGUAGES[self.language]
        }
    
    def run_interactive_mode(self, system_prompt=None):
        """Executa modo interativo contínuo"""
        print("\n🎤 MODO INTERATIVO INICIADO")
        print("Digite 'sair' para encerrar\n")
        
        while True:
            try:
                user_input = input("Fale sua pergunta ou comando (ou 'sair' para encerrar): ").strip()
                
                if user_input.lower() in ['sair', 'exit', 'quit']:
                    print("👋 Encerrando aplicação...")
                    break
                
                if not user_input:
                    print("❌ Entrada vazia. Tente novamente.\n")
                    continue
                
                # Processa a entrada do usuário
                print("\n" + "="*60)
                response_text = self.text_processor.generate_response(
                    user_input,
                    system_prompt=system_prompt
                )
                
                if response_text:
                    # Sintetiza e toca o áudio
                    audio_path = self.text_to_speech.synthesize(
                        response_text,
                        language=self.language
                    )
                    if audio_path:
                        self.text_to_speech.play_audio(audio_path)
                
                print("="*60 + "\n")
                
            except KeyboardInterrupt:
                print("\n👋 Aplicação interrompida pelo usuário")
                break
            except Exception as e:
                print(f"❌ Erro no modo interativo: {e}")
    
    def cleanup(self):
        """Libera recursos"""
        self.recorder.close()
        print("🔌 Recursos liberados")


def main():
    """Função principal"""
    import sys
    
    # Valida se a chave de API está configurada
    from config.settings import OPENAI_API_KEY
    if not OPENAI_API_KEY:
        print("❌ ERRO: OPENAI_API_KEY não está configurada!")
        print("Configure a variável de ambiente ou arquivo .env")
        sys.exit(1)
    
    app = VoiceConversationApp()
    
    try:
        # Define idioma português
        app.set_language('pt')
        
        # Define um prompt do sistema
        system_prompt = (
            "Você é um assistente inteligente e amigável. "
            "Responda de forma clara, concisa e útil. "
            "Sempre em português quando possível."
        )
        
        # Executa ciclo de conversação
        result = app.run_conversation_cycle(
            duration=10,
            system_prompt=system_prompt,
            auto_play=True
        )
        
        if result:
            print("\n📊 RESUMO DA CONVERSAÇÃO:")
            print(f"Entrada do usuário: {result['user_input']}")
            print(f"Resposta da IA: {result['ai_response']}")
            print(f"Idioma: {result['language']}")
        
        # Modo interativo (comentado por padrão)
        # app.run_interactive_mode(system_prompt=system_prompt)
        
    except Exception as e:
        print(f"❌ Erro na execução: {e}")
    finally:
        app.cleanup()


if __name__ == '__main__':
    main()
