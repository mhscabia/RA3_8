# Este é o script principal do compilador.
# O compilador é dividido em três fases:
# 1. Análise Léxica (fase1_lexico/analisador_lexico.py)
# 2. Análise Sintática (fase2_sintatico/analisador_sintatico.py)
# 3. Análise Semântica e Geração de Código (fase3_semantico/analisador_semantico.py)
#
# Para executar o compilador, passe o caminho para o arquivo de teste como argumento.
# Exemplo: python main.py testes/teste1.txt

import sys
from fase1_lexico import analisador_lexico
from fase2_sintatico import analisador_sintatico
from fase3_semantico import analisador_semantico

def main():
    """
    Função principal que executa o compilador.
    """
    if len(sys.argv) != 2:
        print("Uso: python main.py <caminho_para_o_arquivo_de_teste>")
        sys.exit(1)

    nome_arquivo = sys.argv[1]

    # Fase 1: Análise Léxica
    analisador_lexico.analisar(nome_arquivo)
    print("Análise léxica concluída. Tokens salvos em fase1_lexico/tokens.txt")

    # Fase 2: Análise Sintática
    tokens_from_file = analisador_sintatico.ler_tokens()
    analisador_sintatico.analisar(tokens_from_file)
    print("Análise sintática concluída. Árvore sintática salva em fase2_sintatico/arvore_sintatica.json")

    # Fase 3: Análise Semântica
    arvore_sintatica = analisador_semantico.ler_arvore_sintatica()
    output_filename = nome_arquivo.split('/')[-1]
    try:
        analisador_semantico.analisar(arvore_sintatica, output_filename)
        print("Análise semântica concluída.")
    except Exception as e:
        print(f"Erro semântico: {e}")

if __name__ == "__main__":
    main()
