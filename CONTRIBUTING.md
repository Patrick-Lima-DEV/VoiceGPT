# 🤝 Contribuindo para DIO Voz

Obrigado por seu interesse em contribuir! Este documento fornece diretrizes para contribuir ao projeto.

## Como Contribuir

### 1. Reportar Bugs

Abra uma [issue](https://github.com/seu-usuario/dio_voz/issues) com:
- Descrição clara do problema
- Passos para reproduzir
- Versão do Python
- Sistema operacional
- Saída de erro (se houver)

### 2. Sugerir Melhorias

Abra uma [discussion](https://github.com/seu-usuario/dio_voz/discussions) com:
- Descrição da melhoria
- Caso de uso
- Possível implementação

### 3. Enviar Pull Request

1. Fork o repositório
2. Crie uma branch: `git checkout -b feature/sua-feature`
3. Faça suas alterações
4. Teste: `python -m unittest tests.test_app`
5. Commit: `git commit -m 'Add: descrição'`
6. Push: `git push origin feature/sua-feature`
7. Abra um Pull Request

## Padrões de Código

### Python

```python
# Use type hints
def minha_funcao(parametro: str) -> str:
    """Breve descrição.
    
    Args:
        parametro: Descrição do parâmetro
        
    Returns:
        Descrição do retorno
    """
    return parametro
```

### Commits

- `Add:` - Nova feature
- `Fix:` - Correção de bug
- `Docs:` - Documentação
- `Test:` - Testes
- `Refactor:` - Refatoração

## Diretrizes

✅ Faça:
- Manter código limpo
- Adicionar testes para novas features
- Atualizar documentação
- Fazer commits pequenos

❌ Não faça:
- Commitar arquivos `.env` com credenciais
- Commits sem mensagem
- Pull requests enormes
- Remover testes existentes

## Ambiente de Desenvolvimento

```bash
# Clone
git clone https://github.com/seu-usuario/dio_voz.git
cd dio_voz

# Virtual env
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows

# Instale
pip install -r requirements.txt

# Teste
python -m unittest tests.test_app
```

## Licença

Ao contribuir, você concorda que suas contribuições serão licenciadas sob a mesma licença do projeto.

---

Obrigado por contribuir! 🎉
