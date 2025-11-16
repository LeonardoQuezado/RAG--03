#!/usr/bin/env python3
import os
import subprocess
from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.documents import Document

class RAGAcessibilidade:
    def __init__(self):
        self.docs_dir = Path("documentos")
        self.chroma_dir = Path("chroma_db")
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
        )
        self.vectorstore = None
        
    def carregar_documentos(self):
        """Carrega documentos .txt da pasta documentos/"""
        documentos = []
        for arquivo in self.docs_dir.glob("*.txt"):
            with open(arquivo, 'r', encoding='utf-8') as f:
                conteudo = f.read()
                documentos.append(Document(
                    page_content=conteudo,
                    metadata={"source": arquivo.name}
                ))
        print(f"✅ {len(documentos)} documentos carregados")
        return documentos
    
    def criar_vectorstore(self):
        """Cria ou carrega o banco vetorial"""
        if self.chroma_dir.exists():
            print("📂 Carregando banco vetorial existente...")
            self.vectorstore = Chroma(
                persist_directory=str(self.chroma_dir),
                embedding_function=self.embeddings
            )
        else:
            print("🔨 Criando novo banco vetorial...")
            docs = self.carregar_documentos()
            
            # Dividir em chunks
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=500,
                chunk_overlap=50
            )
            chunks = text_splitter.split_documents(docs)
            print(f"📄 {len(chunks)} chunks criados")
            
            # Criar vectorstore
            self.vectorstore = Chroma.from_documents(
                documents=chunks,
                embedding=self.embeddings,
                persist_directory=str(self.chroma_dir)
            )
            print("✅ Banco vetorial criado!")
    
    def buscar_contexto(self, query, k=3):
        """Busca documentos relevantes"""
        docs = self.vectorstore.similarity_search(query, k=k)
        contexto = "\n\n".join([doc.page_content for doc in docs])
        return contexto
    
    def gerar_resposta(self, pergunta):
        """Gera resposta usando Ollama com RAG"""
        contexto = self.buscar_contexto(pergunta)
        
        prompt = f"""Você é um especialista em acessibilidade mobile Android e iOS.

CONTEXTO TÉCNICO:
{contexto}

PERGUNTA DO USUÁRIO: {pergunta}

REGRAS IMPORTANTES:
1. Se perguntarem para CORRIGIR código, você DEVE mostrar o código CORRIGIDO
2. Se perguntarem para CRIAR código, gere código COMPLETO e FUNCIONAL
3. SEMPRE adicione contentDescription em TODOS os ícones e botões
4. Tamanho mínimo de toque: 48.dp (Android) ou 44pt (iOS)
5. Use sintaxe CORRETA do Kotlin/Jetpack Compose ou Swift/SwiftUI
6. Seja DIRETO e OBJETIVO na resposta

RESPOSTA (seja específico e prático):"""
        
        print("\n🤖 Gerando resposta...\n")
        
        # Chama Ollama via subprocess
        result = subprocess.run(
            ["ollama", "run", "llama3.2:3b", prompt],
            capture_output=True,
            text=True
        )
        
        return result.stdout

def main():
    print("=" * 60)
    print("🚀 RAG de Acessibilidade Mobile com Ollama")
    print("=" * 60)
    
    rag = RAGAcessibilidade()
    rag.criar_vectorstore()
    
    print("\n✅ Sistema pronto! Digite suas perguntas (ou 'sair' para encerrar)\n")
    
    while True:
        pergunta = input("\n💬 Você: ").strip()
        
        if pergunta.lower() in ['sair', 'exit', 'quit']:
            print("\n👋 Até mais!")
            break
        
        if not pergunta:
            continue
        
        resposta = rag.gerar_resposta(pergunta)
        print(f"\n🤖 RAG: {resposta}\n")
        print("-" * 60)

if __name__ == "__main__":
    main()
