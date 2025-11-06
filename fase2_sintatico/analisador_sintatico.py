# Integrantes do grupo (ordem alfabética):
# Matheus Henrique Scabia de Jesus - mhscabia
#
# Nome do grupo no Canvas: RA3_8

import json
import re


class Node:
    def __init__(self, type, children=None, value=''):
        self.type = type
        self.children = children if children is not None else []
        self.value = value

    def to_dict(self):
        return {
            'type': self.type,
            'value': self.value,
            'children': [c.to_dict() for c in self.children]
        }


class AnalisadorSintatico:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def parse(self):
        return self.parse_S()

    def parse_S(self):
        if self.peek()[0] == 'PARENTESE_ESQ':
            la1_type = self.tokens[self.pos +
                                   1][0] if self.pos + 1 < len(self.tokens) else None

            if la1_type == 'IF' or la1_type == 'WHILE':
                return self.parse_T()

            la2_type = self.tokens[self.pos +
                                   2][0] if self.pos + 2 < len(self.tokens) else None

            if la1_type == 'NUMERO' and (la2_type == 'KEYWORD' or la2_type == 'MEMORIA'):
                return self.parse_C()
            elif la1_type == 'MEMORIA' and la2_type == 'PARENTESE_DIR':
                return self.parse_C()
            else:
                return self.parse_E()
        else:
            raise Exception(
                f"Erro de sintaxe: esperado '(' mas encontrou {self.peek()}")

    def parse_T(self):
        la1_type = self.tokens[self.pos + 1][0]
        if la1_type == 'IF':
            return self.parse_IF()
        elif la1_type == 'WHILE':
            return self.parse_WHILE()
        else:
            raise Exception("Erro de sintaxe: estrutura de controle inválida")

    def parse_IF(self):
        self.consume('PARENTESE_ESQ')
        self.consume('IF')
        cond = self.parse_S()
        true_expr = self.parse_S()
        false_expr = self.parse_S()
        self.consume('PARENTESE_DIR')
        return Node('IF', children=[cond, true_expr, false_expr])

    def parse_WHILE(self):
        self.consume('PARENTESE_ESQ')
        self.consume('WHILE')
        init = self.parse_S()
        cond = self.parse_S()
        inc = self.parse_S()
        body = self.parse_S()
        self.consume('PARENTESE_DIR')
        return Node('WHILE', children=[init, cond, inc, body])

    def parse_C(self):
        self.consume('PARENTESE_ESQ')
        if self.peek()[0] == 'NUMERO':
            value_node = Node('NUMERO', value=self.consume('NUMERO')[1])
            if self.peek()[0] == 'KEYWORD' and self.peek()[1] == 'RES':
                self.consume('KEYWORD')
                self.consume('PARENTESE_DIR')
                return Node('RES_COMMAND', value=value_node.value)
            elif self.peek()[0] == 'MEMORIA' and self.peek()[1] == 'MEM':
                self.consume('MEMORIA')  # consume MEM
                mem_name = self.consume('MEMORIA')[1]
                self.consume('PARENTESE_DIR')
                return Node('MEM_STORE_COMMAND', children=[value_node], value=mem_name)
            else:
                raise Exception(f"Erro de sintaxe: comando inválido")
        elif self.peek()[0] == 'MEMORIA':
            mem_name = self.consume('MEMORIA')[1]
            self.consume('PARENTESE_DIR')
            return Node('MEM_LOAD_COMMAND', value=mem_name)
        else:
            raise Exception(f"Erro de sintaxe: comando inválido")

    def parse_E(self):
        self.consume('PARENTESE_ESQ')
        op1 = self.parse_O()
        op2 = self.parse_O()

        op_type = self.peek()[0]
        if op_type not in ['OPERADOR', 'DIVISAO_REAL', 'OPERADOR_RELACIONAL']:
            raise Exception(
                f"Erro de sintaxe: esperado operador mas encontrou {self.peek()}")

        op_value = self.consume(op_type)[1]

        self.consume('PARENTESE_DIR')
        return Node('EXPRESSAO', [op1, op2], op_value)

    def parse_O(self):
        if self.peek()[0] == 'NUMERO':
            return Node('NUMERO', value=self.consume('NUMERO')[1])
        elif self.peek()[0] == 'MEMORIA':
            return Node('MEMORIA', value=self.consume('MEMORIA')[1])
        elif self.peek()[0] == 'PARENTESE_ESQ':
            return self.parse_S()
        else:
            raise Exception(
                f"Erro de sintaxe: esperado operando mas encontrou {self.peek()}")

    def peek(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return (None, None)

    def consume(self, expected_type):
        token = self.peek()
        if token[0] == expected_type:
            self.pos += 1
            return token
        else:
            raise Exception(
                f"Erro de sintaxe: esperado {expected_type} mas encontrou {token}")


def analisar(tokens):
    """
    Realiza a análise sintática dos tokens.

    Args:
        tokens (list): A lista de tokens a ser analisada.
    """
    all_trees = []
    for line_tokens in tokens:
        parser = AnalisadorSintatico(line_tokens)
        arvore = parser.parse()
        all_trees.append(arvore)

    with open('fase2_sintatico/arvore_sintatica.json', 'w') as f:
        json.dump([n.to_dict() for n in all_trees], f, indent=4)


def ler_tokens():
    """
    Lê os tokens do arquivo gerado pela análise léxica.

    Returns:
        list: Uma lista de listas de tuplas, onde cada tupla representa um token.
    """
    all_tokens = []
    with open('fase1_lexico/tokens.txt', 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            tokens_line = []
            matches = re.findall(r'\(([^,]+),(.+?)\)', line)
            for match in matches:
                tokens_line.append((match[0], match[1]))

            all_tokens.append(tokens_line)
    return all_tokens
