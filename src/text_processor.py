"""
Módulo para processamento de texto com ChatGPT
"""
from openai import OpenAI
from config.settings import OPENAI_API_KEY, CHAT_MODEL


class TextProcessor:
    """Classe para processar texto com ChatGPT"""
    
    def __init__(self, model=CHAT_MODEL):
        self.client = OpenAI(api_key=OPENAI_API_KEY)
        self.model = model
        self.conversation_history = []
    
    def generate_response(self, user_message, system_prompt=None, temperature=0.7):
        """
        Gera resposta usando ChatGPT
        
        Args:
            user_message (str): Mensagem do usuário
            system_prompt (str): Prompt do sistema (opcional)
            temperature (float): Controla criatividade (0.0-1.0)
        
        Returns:
            str: Resposta gerada pelo modelo
        """
        try:
            print(f"🤖 Processando com ChatGPT...")
            
            messages = self.conversation_history.copy()
            
            # Adiciona prompt do sistema se fornecido
            if system_prompt and not any(m.get('role') == 'system' for m in messages):
                messages.insert(0, {'role': 'system', 'content': system_prompt})
            
            # Adiciona mensagem do usuário
            messages.append({'role': 'user', 'content': user_message})
            
            # Faz requisição à API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                max_tokens=500
            )
            
            assistant_message = response.choices[0].message.content
            
            # Mantém histórico de conversa
            self.conversation_history.append({'role': 'user', 'content': user_message})
            self.conversation_history.append({'role': 'assistant', 'content': assistant_message})
            
            print(f"✅ Resposta gerada:")
            print(f"   {assistant_message}")
            
            return assistant_message
            
        except Exception as e:
            print(f"❌ Erro ao processar texto: {e}")
            return None
    
    def clear_history(self):
        """Limpa o histórico de conversa"""
        self.conversation_history = []
        print("📝 Histórico de conversa limpo")
    
    def get_history(self):
        """Retorna o histórico de conversa"""
        return self.conversation_history
