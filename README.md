# Projeto de Compilador para Linguagem de Expressões Aritméticas

Este projeto consiste em um compilador para uma linguagem de expressões aritméticas simples, desenvolvido como parte da disciplina de Linguagens Formais e Compiladores. O compilador realiza as fases de análise léxica, sintática e semântica, e gera código de montagem para Arduino.

## Funcionalidades

- **Análise Léxica:** Converte o código fonte em uma sequência de tokens.
- **Análise Sintática:** Verifica se a sequência de tokens segue a gramática da linguagem e constrói uma árvore sintática.
- **Análise Semântica:** Realiza a verificação de tipos e outras regras semânticas, gerando uma árvore de atributos.
- **Geração de Código:** Gera código de montagem para Arduino (`.s`) a partir da árvore de atributos.

## Estrutura de Pastas

```
.
├── fase1_lexico/
│   ├── analisador_lexico.py
│   ├── tokens.txt
│   └── codigo_arduino_teste.txt.s
├── fase2_sintatico/
│   ├── analisador_sintatico.py
│   └── arvore_sintatica.json
├── fase3_semantico/
│   ├── analisador_semantico.py
│   ├── arvore_atribuida.json
│   ├── relatorio_semantico.md
│   ├── erros_semanticos.md
│   └── julgamento_tipos.md
├── testes/
│   ├── teste1.txt
│   ├── teste2.txt
│   └── teste3.txt
├── main.py
└── README.md
```

- **`main.py`**: O script principal para executar o compilador.
- **`fase1_lexico/`**: Contém o código do analisador léxico e os arquivos de saída gerados por ele.
- **`fase2_sintatico/`**: Contém o código do analisador sintático e a árvore sintática gerada.
- **`fase3_semantico/`**: Contém o código do analisador semântico e os relatórios e a árvore de atributos gerados.
- **`testes/`**: Contém os arquivos de código fonte de exemplo para serem compilados.
- **`README.md`**: Este arquivo de documentação.

## Pré-requisitos

- Python 3.x

## Como Executar

Para executar o compilador, utilize o seguinte comando no terminal, a partir da raiz do projeto:

```bash
python main.py <caminho_para_o_arquivo_de_teste>
```

Por exemplo, para compilar o arquivo `teste1.txt`:

```bash
python main.py testes/teste1.txt
```

## Entrada e Saída

### Formato da Entrada

O compilador espera como entrada um arquivo de texto contendo expressões aritméticas em notação polonesa reversa (RPN), com cada expressão em uma nova linha.

**Exemplo de Entrada (`testes/teste1.txt`):**

```
(5 3 +)
(10.5 RESULT)
(2.0 5 *)
(1 RES)
((8 2 /) 3 +)
(15 5 %)
(2 3 ^)
(10 5 >)
((1 RES) 100 < (50 30 +) (20 10 +) IF)
(0 VAR)
```

### Arquivos de Saída

Após a execução, o compilador gera os seguintes arquivos:

- **`fase1_lexico/tokens.txt`**: Contém a lista de tokens gerada pela análise léxica.
- **`fase1_lexico/codigo_arduino_<nome_do_teste>.s`**: O código de montagem para Arduino gerado.
- **`fase2_sintatico/arvore_sintatica.json`**: A árvore sintática em formato JSON.
- **`fase3_semantico/arvore_atribuida.json`**: A árvore de atributos em formato JSON.
- **`fase3_semantico/relatorio_semantico.md`**: Um relatório detalhado da análise semântica.
- **`fase3_semantico/erros_semanticos.md`**: Um relatório de erros semânticos encontrados.
- **`fase3_semantico/julgamento_tipos.md`**: Um relatório sobre o julgamento de tipos.

## Desenvolvimento

O compilador foi desenvolvido em três fases principais:

1.  **Análise Léxica (`fase1_lexico/`)**: O `analisador_lexico.py` é responsável por ler o código fonte e dividi-lo em tokens, que são salvos em `tokens.txt`.
2.  **Análise Sintática (`fase2_sintatico/`)**: O `analisador_sintatico.py` utiliza os tokens gerados na fase anterior para construir uma árvore sintática, que é salva em `arvore_sintatica.json`.
3.  **Análise Semântica (`fase3_semantico/`)**: O `analisador_semantico.py` percorre a árvore sintática para realizar a análise de tipos e outras verificações semânticas, gerando a árvore de atributos e os relatórios semânticos.