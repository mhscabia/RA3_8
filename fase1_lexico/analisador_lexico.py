# Integrantes do grupo (ordem alfabética):
# Matheus Henrique Scabia de Jesus - mhscabia
#
# Nome do grupo no Canvas: RA3_8

import re

# Token types
TOKEN_TYPES = {
    'NUMERO': 'NUMERO',
    'OPERADOR': 'OPERADOR',
    'PARENTESE_ESQ': 'PARENTESE_ESQ',
    'PARENTESE_DIR': 'PARENTESE_DIR',
    'KEYWORD': 'KEYWORD',
    'MEMORIA': 'MEMORIA',
    'DIVISAO_REAL': 'DIVISAO_REAL',
    'OPERADOR_RELACIONAL': 'OPERADOR_RELACIONAL',
    'IF': 'IF',
    'WHILE': 'WHILE',
    'UNKNOWN': 'UNKNOWN'
}

# Palavras-chave
KEYWORDS = ['RES']
CONTROL_STRUCTURES = ['IF', 'WHILE']
OPERATORS = ['+', '-', '*', '/', '%', '^']
RELATIONAL_OPERATORS = ['>', '<', '>=', '<=', '==', '!=']


def parse_expressao(linha):
    """
    Analisa uma linha de expressão RPN e a divide em tokens.

    Args:
        linha (str): A linha da expressão a ser analisada.

    Returns:
        list: Uma lista de tuplas, onde cada tupla contém o tipo e o valor do token.
    """
    tokens = []
    i = 0
    while i < len(linha):
        char = linha[i]

        if char.isspace():
            i += 1
            continue

        if char == '(':
            tokens.append((TOKEN_TYPES['PARENTESE_ESQ'], char))
            i += 1
            continue

        if char == ')':
            tokens.append((TOKEN_TYPES['PARENTESE_DIR'], char))
            i += 1
            continue

        if char in OPERATORS:
            tokens.append((TOKEN_TYPES['OPERADOR'], char))
            i += 1
            continue

        if char == '|':
            tokens.append((TOKEN_TYPES['DIVISAO_REAL'], char))
            i += 1
            continue

        # Operadores relacionais
        if char in ['>', '<', '=', '!']:
            if i + 1 < len(linha) and linha[i+1] == '=':
                tokens.append((TOKEN_TYPES['OPERADOR_RELACIONAL'], char + '='))
                i += 2
                continue
            elif char in ['>', '<', '!']:
                tokens.append((TOKEN_TYPES['OPERADOR_RELACIONAL'], char))
                i += 1
                continue
            else:
                tokens.append((TOKEN_TYPES['UNKNOWN'], char))
                i += 1
                continue

        # Números
        if char.isdigit() or (char == '.' and i + 1 < len(linha) and linha[i+1].isdigit()):
            num_str = ''
            while i < len(linha) and (linha[i].isdigit() or linha[i] == '.'):
                num_str += linha[i]
                i += 1

            # Validação de número
            if re.match(r'^\d+(\.\d{1,2})?$', num_str):
                tokens.append((TOKEN_TYPES['NUMERO'], num_str))
            else:
                tokens.append((TOKEN_TYPES['UNKNOWN'], num_str))
            continue

        # Palavras-chave e Memória
        if char.isalpha():
            word = ''
            while i < len(linha) and (linha[i].isalnum() or linha[i] == '_'):
                word += linha[i]
                i += 1

            if word in KEYWORDS:
                tokens.append((TOKEN_TYPES['KEYWORD'], word))
            elif word in CONTROL_STRUCTURES:
                tokens.append((TOKEN_TYPES[word], word))
            else:
                tokens.append((TOKEN_TYPES['MEMORIA'], word))
            continue

        # Caractere desconhecido
        tokens.append((TOKEN_TYPES['UNKNOWN'], char))
        i += 1

    return tokens


def format_tokens(all_tokens):
    """
    Formata uma lista de tokens em uma string.

    Args:
        all_tokens (list): A lista de tokens a ser formatada.

    Returns:
        str: A string formatada.
    """
    output = ''
    for tokens in all_tokens:
        output += ' '.join([f'({token_type},{token_value})' for token_type,
                           token_value in tokens]) + '\n'
    return output


def analisar(nome_arquivo):
    """
    Realiza a análise léxica de um arquivo de entrada e salva os tokens em um arquivo.

    Args:
        nome_arquivo (str): O caminho para o arquivo de entrada.

    Returns:
        list: Uma lista de listas de tokens, onde cada lista interna representa uma linha do arquivo.
    """
    all_tokens = []
    with open(nome_arquivo, 'r') as f:
        for linha in f:
            linha = linha.strip()
            if linha:
                tokens = parse_expressao(linha)
                all_tokens.append(tokens)

    with open('fase1_lexico/tokens.txt', 'w') as f:
        f.write(format_tokens(all_tokens))

    return all_tokens
