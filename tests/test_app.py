"""
Testes unitários para a aplicação de conversação por voz
"""
import unittest
import os
import tempfile
from unittest.mock import patch, MagicMock
from src.text_processor import TextProcessor
from src.text_to_speech import TextToSpeech
from config.settings import SUPPORTED_LANGUAGES


class TestTextProcessor(unittest.TestCase):
    """Testes para o processador de texto"""
    
    def setUp(self):
        self.processor = TextProcessor()
    
    def test_clear_history(self):
        """Testa limpeza de histórico"""
        self.processor.conversation_history = [{'role': 'user', 'content': 'teste'}]
        self.processor.clear_history()
        self.assertEqual(len(self.processor.conversation_history), 0)
    
    def test_get_history(self):
        """Testa obtenção de histórico"""
        history = self.processor.get_history()
        self.assertIsInstance(history, list)


class TestTextToSpeech(unittest.TestCase):
    """Testes para síntese de fala"""
    
    def setUp(self):
        self.tts = TextToSpeech()
    
    def test_supported_languages(self):
        """Testa idiomas suportados"""
        for lang_code in SUPPORTED_LANGUAGES.keys():
            self.assertIn(lang_code, ['pt', 'en', 'es', 'fr', 'de', 'it', 'ja', 'zh'])
    
    def test_empty_text_validation(self):
        """Testa validação de texto vazio"""
        result = self.tts.synthesize("")
        self.assertIsNone(result)
    
    @patch('src.text_to_speech.gTTS')
    def test_synthesize_success(self, mock_gtts):
        """Testa síntese com sucesso"""
        mock_instance = MagicMock()
        mock_gtts.return_value = mock_instance
        
        with tempfile.TemporaryDirectory() as temp_dir:
            with patch('config.settings.AUDIO_DIR', temp_dir):
                result = self.tts.synthesize("Teste de síntese")
                self.assertIsNotNone(result)
                mock_instance.save.assert_called()


class TestSupportedLanguages(unittest.TestCase):
    """Testes para idiomas suportados"""
    
    def test_supported_languages_not_empty(self):
        """Testa se há idiomas suportados"""
        self.assertGreater(len(SUPPORTED_LANGUAGES), 0)
    
    def test_portuguese_supported(self):
        """Testa se português é suportado"""
        self.assertIn('pt', SUPPORTED_LANGUAGES)
    
    def test_english_supported(self):
        """Testa se inglês é suportado"""
        self.assertIn('en', SUPPORTED_LANGUAGES)


if __name__ == '__main__':
    unittest.main()
