"""
Script de teste rápido - Valida a instalação
"""
import sys


def check_imports():
    """Verifica se todas as dependências estão instaladas"""
    
    print("🔍 Verificando dependências...\n")
    
    dependencies = {
        'openai': 'OpenAI API',
        'gtts': 'Google Text-to-Speech',
        'dotenv': 'Python Dotenv',
        'pyaudio': 'PyAudio',
        'numpy': 'NumPy',
    }
    
    failed = []
    
    for module, name in dependencies.items():
        try:
            __import__(module)
            print(f"✅ {name} instalado")
        except ImportError:
            print(f"❌ {name} NÃO instalado")
            failed.append(module)
    
    if failed:
        print(f"\n❌ Instale os módulos faltantes:")
        print(f"pip install {' '.join(failed)}")
        return False
    
    print("\n✅ Todas as dependências estão instaladas!")
    return True


def check_configuration():
    """Verifica se as configurações estão corretas"""
    
    print("\n🔍 Verificando configurações...\n")
    
    try:
        from config.settings import (
            OPENAI_API_KEY,
            DEFAULT_LANGUAGE,
            SUPPORTED_LANGUAGES,
            AUDIO_DIR
        )
        
        print(f"✅ Configurações carregadas")
        print(f"   Idioma padrão: {DEFAULT_LANGUAGE}")
        print(f"   Idiomas suportados: {len(SUPPORTED_LANGUAGES)}")
        print(f"   Diretório de áudio: {AUDIO_DIR}")
        
        if not OPENAI_API_KEY or OPENAI_API_KEY == 'sua_chave_api_openai_aqui':
            print(f"\n⚠️  OPENAI_API_KEY não configurada!")
            print(f"    Configure o arquivo .env com sua chave")
            return False
        
        print(f"✅ OPENAI_API_KEY configurada")
        return True
        
    except Exception as e:
        print(f"❌ Erro ao carregar configurações: {e}")
        return False


def test_text_processor():
    """Testa processador de texto"""
    
    print("\n🔍 Testando processador de texto...\n")
    
    try:
        from src.text_processor import TextProcessor
        
        processor = TextProcessor()
        print(f"✅ TextProcessor inicializado")
        
        # Testa histórico
        processor.clear_history()
        print(f"✅ Histórico limpo")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro ao testar TextProcessor: {e}")
        return False


def test_text_to_speech():
    """Testa síntese de fala"""
    
    print("\n🔍 Testando síntese de fala...\n")
    
    try:
        from src.text_to_speech import TextToSpeech
        
        tts = TextToSpeech()
        print(f"✅ TextToSpeech inicializado")
        
        # Testa validação
        result = tts.synthesize("")
        if result is None:
            print(f"✅ Validação de entrada vazia funciona")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro ao testar TextToSpeech: {e}")
        return False


def main():
    """Função principal de teste"""
    
    print("="*60)
    print("🧪 TESTE DE INSTALAÇÃO - DIO VOZ")
    print("="*60 + "\n")
    
    results = []
    
    # 1. Verifica imports
    results.append(("Dependências", check_imports()))
    
    # 2. Verifica configuração
    results.append(("Configuração", check_configuration()))
    
    # 3. Testa módulos
    results.append(("TextProcessor", test_text_processor()))
    results.append(("TextToSpeech", test_text_to_speech()))
    
    # Resumo
    print("\n" + "="*60)
    print("📊 RESUMO DOS TESTES")
    print("="*60)
    
    for test_name, result in results:
        status = "✅ PASSOU" if result else "❌ FALHOU"
        print(f"{test_name}: {status}")
    
    all_passed = all(result for _, result in results)
    
    if all_passed:
        print("\n✨ TUDO OK! A aplicação está pronta para usar.")
        print("\nPróximos passos:")
        print("  1. python examples.py    (para testar com exemplos)")
        print("  2. python main.py        (para usar a aplicação)")
        return 0
    else:
        print("\n❌ Alguns testes falharam. Verifique as mensagens acima.")
        return 1


if __name__ == '__main__':
    sys.exit(main())
