#!/bin/bash

echo "============================================================"
echo "🚀 RAG de Acessibilidade Mobile - Menu Principal"
echo "============================================================"

# Ativar ambiente virtual
source venv/bin/activate

echo ""
echo "Escolha uma opção:"
echo "1) Modo interativo (fazer perguntas)"
echo "2) Executar testes automáticos"
echo "3) Sair"
echo ""

read -p "Opção: " opcao

case $opcao in
    1)
        echo "Iniciando modo interativo..."
        python3 rag_ollama.py
        ;;
    2)
        echo "Executando testes automáticos..."
        python3 teste_comparacao.py
        ;;
    3)
        echo "👋 Até mais!"
        exit 0
        ;;
    *)
        echo "❌ Opção inválida"
        exit 1
        ;;
esac
