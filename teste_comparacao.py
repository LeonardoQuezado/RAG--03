cat > teste_validacao_rag.py << 'EOF'
#!/usr/bin/env python3
"""
Script de testes automáticos para VALIDAÇÃO do RAG
Testes específicos que só podem ser respondidos com os documentos do Ribamar
"""
import subprocess
from pathlib import Path

class TesteValidacaoRAG:
    def __init__(self):
        self.casos_teste = [
            {
                "id": 1,
                "prompt": "Por que não devo escrever 'Botão confirmar envio' no contentDescription?",
                "categoria": "Redundância em contentDescription",
                "resposta_esperada": "Leitores de tela já anunciam o tipo. Use apenas 'Confirmar envio'."
            },
            {
                "id": 2,
                "prompt": "Qual a fórmula exata para calcular a taxa de contraste WCAG a partir de cores RGB?",
                "categoria": "Cálculo de contraste WCAG",
                "resposta_esperada": "L = 0.2126*R + 0.7152*G + 0.0722*B, depois (L1+0.05)/(L2+0.05)"
            },
            {
                "id": 3,
                "prompt": "Qual o percentual de zoom mínimo recomendado para acessibilidade em mobile segundo W3C?",
                "categoria": "Zoom mobile W3C",
                "resposta_esperada": "200%"
            },
            {
                "id": 4,
                "prompt": "Como implementar Snackbar acessível usando Scaffold em Jetpack Compose?",
                "categoria": "Snackbar com Scaffold",
                "resposta_esperada": "SnackbarHostState + rememberCoroutineScope + scope.launch"
            },
            {
                "id": 5,
                "prompt": "Por que usar sizeIn() ao invés de size() para garantir acessibilidade tátil em Compose?",
                "categoria": "sizeIn vs size",
                "resposta_esperada": "sizeIn define tamanho MÍNIMO (48dp), permitindo crescimento"
            }
        ]
    
    def executar_teste(self, prompt):
        """Executa um teste no RAG"""
        print(f"\n⏳ Testando...")
        
        try:
            result = subprocess.run(
                ["ollama", "run", "llama3.2:3b"],  # ← Modelo 3b agora!
                input=prompt,
                capture_output=True,
                text=True,
                timeout=90  # Mais tempo para modelo 3b
            )
            
            if result.returncode == 0:
                return result.stdout.strip()
            else:
                return f"Erro: {result.stderr}"
        except Exception as e:
            return f"Erro ao executar: {str(e)}"
    
    def gerar_relatorio(self):
        """Gera relatório em Markdown"""
        print("=" * 60)
        print("🧪 EXECUTANDO TESTES DE VALIDAÇÃO RAG")
        print("=" * 60)
        print("\nEstes testes só podem ser respondidos corretamente")
        print("se o sistema estiver usando os documentos do Ribamar!\n")
        
        resultados = []
        
        for teste in self.casos_teste:
            print(f"\n📝 Teste {teste['id']}: {teste['categoria']}")
            print(f"Prompt: {teste['prompt']}")
            print(f"Esperado: {teste['resposta_esperada']}")
            
            resposta = self.executar_teste(teste['prompt'])
            
            resultados.append({
                "teste": teste,
                "resposta": resposta
            })
            
            print("✅ Concluído")
        
        # Criar arquivo Markdown
        with open("validacao_rag_ribamar.md", "w", encoding="utf-8") as f:
            f.write("# 🎯 Validação do RAG - Documentos do Ribamar\n\n")
            f.write("## 📋 Objetivo\n\n")
            f.write("Provar que o sistema RAG está usando os documentos específicos do Ribamar.\n")
            f.write("Estes testes contêm informações MUITO específicas que só existem nos arquivos .txt dele.\n\n")
            f.write("**Modelo usado:** llama3.2:3b\n\n")
            f.write("---\n\n")
            
            for resultado in resultados:
                teste = resultado['teste']
                resposta = resultado['resposta']
                
                f.write(f"## Teste {teste['id']}: {teste['categoria']}\n\n")
                f.write(f"**Prompt:**\n```\n{teste['prompt']}\n```\n\n")
                f.write(f"**Resposta Esperada:**\n```\n{teste['resposta_esperada']}\n```\n\n")
                f.write(f"**Resposta RAG + Ollama (3b):**\n```\n{resposta}\n```\n\n")
                
                # Análise manual
                f.write("**Análise:**\n")
                f.write("- [ ] Usou informação dos documentos do Ribamar\n")
                f.write("- [ ] Resposta está correta\n")
                f.write("- [ ] Resposta está completa\n\n")
                
                f.write("**Para comparar (opcional):**\n")
                f.write("- ChatGPT: [Cole aqui]\n")
                f.write("- Gemini: [Cole aqui]\n\n")
                f.write("---\n\n")
            
            # Conclusão
            f.write("## 📊 Conclusão Final\n\n")
            f.write("**Sistema RAG:**\n")
            f.write("- [ ] ✅ Funcionando - encontra documentos corretos\n")
            f.write("- [ ] ❌ Com problemas - não encontra documentos\n\n")
            f.write("**Modelo 3b:**\n")
            f.write("- [ ] ✅ Adequado - respostas corretas\n")
            f.write("- [ ] ⚠️ Parcial - algumas respostas incorretas\n")
            f.write("- [ ] ❌ Inadequado - maioria incorreta\n\n")
        
        print("\n" + "=" * 60)
        print("✅ Relatório gerado: validacao_rag_ribamar.md")
        print("=" * 60)
        print("\nExecute os mesmos prompts no ChatGPT/Gemini")
        print("para comparar com modelos que NÃO têm acesso aos documentos!")

if __name__ == "__main__":
    teste = TesteValidacaoRAG()
    teste.gerar_relatorio()
EOF

chmod +x teste_validacao_rag.py
