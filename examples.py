"""
Script de exemplo - Modo de Teste com Entrada de Texto
Útil para testar a aplicação sem microfone
"""
from src.text_processor import TextProcessor
from src.text_to_speech import TextToSpeech
from config.settings import DEFAULT_LANGUAGE, SUPPORTED_LANGUAGES


def example_text_mode():
    """Exemplo usando entrada de texto"""
    
    print("\n" + "="*60)
    print("📝 EXEMPLO - MODO TEXTO")
    print("="*60 + "\n")
    
    text_processor = TextProcessor()
    text_to_speech = TextToSpeech()
    
    # Define sistema prompt
    system_prompt = (
        "Você é um assistente inteligente especializado em tecnologia. "
        "Responda de forma clara e concisa em português."
    )
    
    # Exemplos de perguntas
    questions = [
        "O que é inteligência artificial?",
        "Explique sobre aprendizado de máquina",
        "Como funcionam as redes neurais?"
    ]
    
    for question in questions:
        print(f"\n❓ Pergunta: {question}")
        
        # Processa com ChatGPT
        response = text_processor.generate_response(
            question,
            system_prompt=system_prompt
        )
        
        if response:
            # Sintetiza em áudio
            audio_path = text_to_speech.synthesize(
                response,
                language=DEFAULT_LANGUAGE
            )
            
            if audio_path:
                print(f"🎵 Áudio salvo em: {audio_path}")
        
        print("-" * 60)


def example_multilingual():
    """Exemplo multi-idioma"""
    
    print("\n" + "="*60)
    print("🌍 EXEMPLO - MODO MULTI-IDIOMA")
    print("="*60 + "\n")
    
    text_to_speech = TextToSpeech()
    
    texts = {
        'pt': "Olá! Como você está hoje?",
        'en': "Hello! How are you today?",
        'es': "¡Hola! ¿Cómo estás hoy?",
        'fr': "Bonjour! Comment allez-vous?",
        'de': "Hallo! Wie geht es dir heute?"
    }
    
    for lang_code, text in texts.items():
        language_name = SUPPORTED_LANGUAGES.get(lang_code, 'Desconhecido')
        print(f"\n🗣️ {language_name.capitalize()}: {text}")
        
        audio_path = text_to_speech.synthesize(
            text,
            language=lang_code
        )
        
        if audio_path:
            print(f"✅ Áudio criado")


def example_conversation_with_history():
    """Exemplo com histórico de conversa"""
    
    print("\n" + "="*60)
    print("💬 EXEMPLO - CONVERSA COM HISTÓRICO")
    print("="*60 + "\n")
    
    text_processor = TextProcessor()
    
    system_prompt = (
        "Você é um assistente amigável. "
        "Mantenha a coerência nas respostas considerando o contexto anterior."
    )
    
    conversation = [
        "Qual é o seu nome?",
        "Quais são suas principais funções?",
        "Você pode me ajudar com programação?",
    ]
    
    for user_message in conversation:
        print(f"👤 Usuário: {user_message}")
        
        response = text_processor.generate_response(
            user_message,
            system_prompt=system_prompt
        )
        
        if response:
            print(f"🤖 Assistente: {response}\n")
    
    # Mostra histórico
    print("\n📋 Histórico da Conversa:")
    history = text_processor.get_history()
    for msg in history:
        role = "Usuário" if msg['role'] == 'user' else "Assistente"
        print(f"{role}: {msg['content']}")


if __name__ == '__main__':
    # Execute os exemplos
    example_text_mode()
    print("\n" + "="*60 + "\n")
    example_multilingual()
    print("\n" + "="*60 + "\n")
    example_conversation_with_history()
