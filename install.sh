#!/bin/bash

echo "============================================================"
echo "🚀 INSTALAÇÃO - RAG de Acessibilidade Mobile com Ollama"
echo "============================================================"

# Verificar se está no Ubuntu/Linux
if [ ! -f /etc/os-release ]; then
    echo "❌ Este script foi feito para Ubuntu/Linux"
    exit 1
fi

# Instalar Ollama se não estiver instalado
if ! command -v ollama &> /dev/null; then
    echo "📥 Instalando Ollama..."
    curl -fsSL https://ollama.com/install.sh | sh
else
    echo "✅ Ollama já instalado"
fi

# Baixar modelo
echo ""
echo "📥 Baixando modelo llama3.2:1b (isso pode demorar 5-10min)..."
ollama pull llama3.2:1b

# Criar ambiente virtual Python
echo ""
echo "🐍 Criando ambiente virtual Python..."
python3 -m venv venv

# Ativar ambiente virtual e instalar dependências
echo ""
echo "📦 Instalando dependências Python..."
source venv/bin/activate
pip install --upgrade pip
pip install chromadb sentence-transformers langchain==1.0.4 langchain-community==0.4.1 langchain-core==1.0.3 langchain-text-splitters==1.0.0

echo ""
echo "============================================================"
echo "✅ INSTALAÇÃO CONCLUÍDA!"
echo "============================================================"
echo ""
echo "Para usar o sistema:"
echo "1. source venv/bin/activate"
echo "2. python3 rag_ollama.py"
echo ""
echo "Ou use: ./start.sh"
echo ""
