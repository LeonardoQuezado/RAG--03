#!/usr/bin/env python3
"""
Script de testes automáticos para VALIDAÇÃO do RAG
"""
import subprocess

class TesteValidacaoRAG:
    def __init__(self):
        self.casos_teste = [
            {
                "id": 1,
                "prompt": "Por que não devo escrever 'Botão confirmar envio' no contentDescription?",
                "categoria": "Redundância em contentDescription"
            },
            {
                "id": 2,
                "prompt": "Qual a fórmula exata para calcular a taxa de contraste WCAG a partir de cores RGB?",
                "categoria": "Cálculo de contraste WCAG"
            },
            {
                "id": 3,
                "prompt": "Qual o percentual de zoom mínimo recomendado para acessibilidade em mobile segundo W3C?",
                "categoria": "Zoom mobile W3C"
            },
            {
                "id": 4,
                "prompt": "Como implementar Snackbar acessível usando Scaffold em Jetpack Compose?",
                "categoria": "Snackbar com Scaffold"
            },
            {
                "id": 5,
                "prompt": "Por que usar sizeIn() ao invés de size() para garantir acessibilidade tátil em Compose?",
                "categoria": "sizeIn vs size"
            }
        ]
    
    def executar_teste(self, prompt):
        print(f"\n⏳ Testando...")
        try:
            result = subprocess.run(
                ["ollama", "run", "llama3.2:3b"],
                input=prompt,
                capture_output=True,
                text=True,
                timeout=90
            )
            if result.returncode == 0:
                return result.stdout.strip()
            else:
                return f"Erro: {result.stderr}"
        except Exception as e:
            return f"Erro: {str(e)}"
    
    def gerar_relatorio(self):
        print("=" * 60)
        print("🧪 EXECUTANDO TESTES DE VALIDAÇÃO RAG")
        print("=" * 60)
        
        resultados = []
        
        for teste in self.casos_teste:
            print(f"\n📝 Teste {teste['id']}: {teste['categoria']}")
            resposta = self.executar_teste(teste['prompt'])
            resultados.append({"teste": teste, "resposta": resposta})
            print("✅ Concluído")
        
        with open("validacao_rag.md", "w", encoding="utf-8") as f:
            f.write("# Validação RAG - Modelo 3b\n\n")
            for r in resultados:
                f.write(f"## Teste {r['teste']['id']}: {r['teste']['categoria']}\n\n")
                f.write(f"**Prompt:** {r['teste']['prompt']}\n\n")
                f.write(f"**Resposta:**\n```\n{r['resposta']}\n```\n\n---\n\n")
        
        print("\n✅ Relatório: validacao_rag.md")

if __name__ == "__main__":
    teste = TesteValidacaoRAG()
    teste.gerar_relatorio()
