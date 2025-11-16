
-  Modelo local (Ollama) - funciona offline
-  RAG com documentos de acessibilidade mobile
-  Gera código acessível (Kotlin/Swift)
-  Identifica problemas de acessibilidade

## 🔧 Requisitos

- Ubuntu 20.04+ ou similar
- Python 3.8+
- 8GB+ RAM (16GB recomendado)
- 5GB espaço em disco

##  Instalação Automática
```bash
# Descompactar (se necessário)
tar -xzf rag-acessibilidade.tar.gz
cd rag-acessibilidade/

# Instalar tudo automaticamente
./install.sh
```

A instalação demora **10-15 minutos** e instala:
- Ollama
- Modelo llama3.2:1b (~1.3GB)
- Dependências Python
- Banco vetorial ChromaDB

## 🚀 Uso Rápido

### Opção 1: Menu Interativo (Recomendado)
```bash
./start.sh
```

Escolha:
- **Opção 1**: Fazer perguntas interativamente
- **Opção 2**: Executar testes automáticos

### Opção 2: Manual
```bash
# Ativar ambiente virtual
source venv/bin/activate

# Modo interativo
python3 rag_ollama.py

# Testes automáticos
python3 teste_comparacao.py
```

## 💬 Exemplos de Uso
```
💬 Você: Crie uma tela de login acessível em Kotlin
💬 Você: Qual o contraste mínimo para texto?
💬 Você: Crie um botão acessível em Swift
💬 Você: Liste práticas de acessibilidade mobile
```

## 📊 Testes Automáticos

O sistema inclui 5 testes pré-configurados:
```bash
python3 teste_comparacao.py
```

Gera arquivo `resultados_teste.md` com:
- Respostas do RAG
- Espaços para colar respostas do ChatGPT/Gemini
- Comparação lado a lado

## 📁 Estrutura de Arquivos
```
rag-acessibilidade/
├── documentos/              # 6 arquivos .txt de acessibilidade
├── chroma_db/              # Banco vetorial (criado automaticamente)
├── venv/                   # Ambiente virtual Python
├── rag_ollama.py          # Sistema RAG principal
├── teste_comparacao.py    # Testes automáticos
├── install.sh             # Instalação automática
├── start.sh               # Menu interativo
├── README.md              # Este arquivo
└── requirements.txt       # Dependências Python
```


## 📚 Documentos Incluídos

1. Fundamentos de acessibilidade mobile
2. Android com Jetpack Compose
3. iOS com Swift/SwiftUI
4. Padrões UI/UX acessíveis
5. Requisitos legais
6. Testes de acessibilidade

## Formas de melhoria 1

```
  Modelo maior(atual e o llama 3.2:1b)
  
ollama pull llama3.2:3b     # Modelo médio (2GB)
ollama pull llama3.1:8b     # Modelo grande (4.7GB)
```


# Editar rag_ollama.py
nano rag_ollama.py
# Trocar "llama3.2:3b" por "llama3.2:*b"


## Formas de melhoria 2
Adicionar mais documentos .txt na pasta
# RAG--03
