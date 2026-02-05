# 🔒 Segurança - Gerenciamento de Credenciais (OPÇÃO 3)

## Implementação de Segurança: .env.local Pattern

Este projeto implementa a **OPÇÃO 3** para gerenciamento seguro de credenciais usando `python-dotenv`:

### 📋 O que foi implementado:

#### 1. **Arquivos de Configuração**
- **`.env.local`** (LOCAL APENAS - Nunca commit): Contém credenciais reais
  - `OPENAI_API_KEY=sk-proj-...` (sua chave real de API)
  - Variáveis de configuração local
  - **Ignorado pelo Git** (está no `.gitignore`)

- **`.env.example`** (NO GITHUB): Template público
  ```env
  OPENAI_API_KEY=sua_chave_aqui
  DEFAULT_LANGUAGE=pt
  DEFAULT_VOICE_LANGUAGE=pt
  ```

#### 2. **Configuração do .gitignore**
```ignore
# Environment Variables (NEVER commit .env files with credentials)
.env
.env.local
.env.*.local
.env.prod
.env.development.local
.env.test.local
```

#### 3. **Atualização de config/settings.py**
```python
from pathlib import Path
from dotenv import load_dotenv

# Carrega variáveis do arquivo .env.local (local, não commitado) ou .env (template)
env_path = Path(__file__).parent.parent / '.env.local'
if not env_path.exists():
    env_path = Path(__file__).parent.parent / '.env'

load_dotenv(dotenv_path=env_path)
```

### ✅ Benefícios de Segurança

| Aspecto | Antes | Depois |
|--------|--------|--------|
| **Credenciais no GitHub** | ⚠️ Risco alto | ✅ Impossível |
| **API Key exposta** | ⚠️ Sim | ✅ Não |
| **Template para outros** | ❌ Não | ✅ `.env.example` |
| **Configuração local** | ⚠️ Compartilhada | ✅ Privada |

### 🚀 Como Usar

#### Para Desenvolvedores (seu computador)

1. **Primeira execução:**
   ```bash
   # Copie o template
   cp .env.example .env.local
   
   # Adicione sua API key
   # Edite .env.local e substitua:
   OPENAI_API_KEY=sk-proj-SEU_OPENAI_API_KEY_AQUI
   ```

2. **Teste a configuração:**
   ```bash
   python test_installation.py
   ```

3. **Use normalmente:**
   ```bash
   python main.py           # Modo interativo
   python examples.py       # Exemplos
   ```

#### Para Contribuidores (clonando o repo)

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/SEU_USER/dio_voz.git
   cd dio_voz
   ```

2. **Crie seu `.env.local`:**
   ```bash
   cp .env.example .env.local
   ```

3. **Configure sua chave:**
   - Edite `.env.local`
   - Adicione `OPENAI_API_KEY=sua_chave_aqui`

4. **Instale e teste:**
   ```bash
   pip install -r requirements.txt
   python test_installation.py
   ```

### ⚠️ Nunca Faça Isto

```bash
# ❌ NÃO adicione .env ao Git
git add .env

# ❌ NÃO commita sua chave API
git commit -m "Add API key"

# ❌ NÃO deixe credenciais em commits
git push origin main
```

### 🔍 Verificação de Segurança

Para garantir que `.env.local` não será commitado:

```bash
# Verifique o status do Git
git status

# Saída esperada:
# On branch main
# Untracked files:
#   .env.local
# (use "git add <file>..." to include in what will be committed)

# .env.local NÃO deve aparecer em "Changes to be committed"
```

### 📊 Estrutura de Arquivos de Configuração

```
dio_voz/
├── .env.example          ✅ Template público (no GitHub)
├── .env.local           ⚠️ Credenciais reais (NÃO no GitHub)
├── .gitignore           ✅ Configurado para .env*
├── config/
│   └── settings.py      ✅ Carrega .env.local ou .env
└── main.py
```

### 🛡️ Camadas de Proteção

1. **Gitignore**: `.env.local` não é commitado
2. **Carregamento dinâmico**: `config/settings.py` busca arquivo correto
3. **Template público**: `.env.example` serve como documentação
4. **CI/CD seguro**: GitHub Actions usa secrets (não arquivos)
5. **Documentação**: Este arquivo (SEGURANCA.md) explica o padrão

### 🔐 Para Usar em GitHub Actions (Próximo Passo)

Se desejar usar Secrets do GitHub:

1. **Vá para Settings → Secrets and variables → Actions**
2. **Crie um novo Secret:**
   - Name: `OPENAI_API_KEY`
   - Value: `sk-proj-seu_api_key`

3. **No workflow (`.github/workflows/tests.yml`):**
   ```yaml
   env:
     OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
   ```

### ✨ Resumo de Segurança

✅ **Credenciais protegidas** - `.env.local` nunca é commitado  
✅ **Template fornecido** - `.env.example` mostra estrutura  
✅ **Carregamento inteligente** - `settings.py` busca arquivo certo  
✅ **Gitignore configurado** - Múltiplos padrões de `.env*`  
✅ **Documentação clara** - Este arquivo e comentários no código  
✅ **Pronto para produção** - OPÇÃO 3 é padrão de indústria  

---

**Data de Implementação:** 2024  
**Padrão:** OPÇÃO 3 - `.env.local` com `python-dotenv`  
**Status:** ✅ Implementado e Testado
