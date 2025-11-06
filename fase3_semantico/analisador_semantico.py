# Integrantes do grupo (ordem alfabética):
# Matheus Henrique Scabia de Jesus - mhscabia
#
# Nome do grupo no Canvas: RA3_8

import json


class TabelaSimbolos:
    def __init__(self):
        self.simbolos = {}

    def declarar(self, nome, tipo):
        self.simbolos[nome] = {'tipo': tipo, 'inicializada': True}

    def usar(self, nome):
        if nome not in self.simbolos:
            raise Exception(
                f"Erro semântico: variável '{nome}' não declarada.")
        if not self.simbolos[nome]['inicializada']:
            raise Exception(
                f"Erro semântico: variável '{nome}' não inicializada.")
        return self.simbolos[nome]['tipo']


class AnalisadorSemantico:
    def __init__(self, arvore):
        self.arvore = arvore
        self.tabela_simbolos = TabelaSimbolos()
        self.arvore_atribuida = []
        self.erros = []

    def analisar(self, output_filename):
        for no in self.arvore:
            try:
                self.arvore_atribuida.append(self.visitar(no))
            except Exception as e:
                self.erros.append(str(e))
        self.gerar_arvore_atribuida(output_filename)
        self.gerar_relatorio_semantico(output_filename)
        self.gerar_julgamento_tipos(output_filename)
        self.gerar_erros_semanticos(output_filename)

    def visitar(self, no):
        metodo = f'visitar_{no["type"].lower()}'
        if hasattr(self, metodo):
            return getattr(self, metodo)(no)
        else:
            # Generic visitor for nodes with children
            filhos_atribuidos = [self.visitar(filho)
                                 for filho in no['children']]
            no['children'] = filhos_atribuidos
            return no

    def gerar_arvore_atribuida(self, output_filename):
        with open(f'fase3_semantico/arvore_atribuida_{output_filename}.json', 'w') as f:
            json.dump(self.arvore_atribuida, f, indent=4)

    def gerar_relatorio_semantico(self, output_filename):
        with open(f'fase3_semantico/relatorio_semantico_{output_filename}.md', 'w') as f:
            f.write("# Relatório Semântico\n\n")
            f.write(f"Total de erros semânticos: {len(self.erros)}\n\n")
            f.write("## Tabela de Símbolos\n\n")
            f.write("| Nome | Tipo | Inicializada |\n")
            f.write("|---|---|---|")
            for nome, info in self.tabela_simbolos.simbolos.items():
                f.write(
                    f"| {nome} | {info['tipo']} | {info['inicializada']} |\n")

    def gerar_julgamento_tipos(self, output_filename):
        with open(f'fase3_semantico/julgamento_tipos_{output_filename}.md', 'w') as f:
            f.write("# Julgamento de Tipos\n\n")
            # Simple traversal to print type judgments
            for no in self.arvore_atribuida:
                self._escrever_julgamento_tipo(f, no)

    def _escrever_julgamento_tipo(self, f, no):
        if no and 'tipo' in no and no['tipo'] is not None:
            f.write(
                f"- Expressão `{no.get('value', '')}` avaliada para o tipo `{no['tipo']}`\n")
        if no and 'children' in no:
            for child in no['children']:
                self._escrever_julgamento_tipo(f, child)

    def gerar_erros_semanticos(self, output_filename):
        with open(f'fase3_semantico/erros_semanticos_{output_filename}.md', 'w') as f:
            f.write("# Erros Semânticos\n\n")
            if not self.erros:
                f.write("Nenhum erro semântico encontrado.\n")
            else:
                for erro in self.erros:
                    f.write(f"- {erro}\n")

    def visitar_expressao(self, no):
        filhos_atribuidos = [self.visitar(filho) for filho in no['children']]
        no['children'] = filhos_atribuidos
        tipos_filhos = [filho['tipo'] for filho in filhos_atribuidos]
        op = no['value']

        if op in ['+', '-', '*']:
            if 'real' in tipos_filhos:
                no['tipo'] = 'real'
            else:
                no['tipo'] = 'int'
        elif op in ['/', '%']:
            if any(t != 'int' for t in tipos_filhos):
                raise Exception(
                    f"Erro semântico: o operador '{op}' exige operandos do tipo int.")
            no['tipo'] = 'int'
        elif op == '^':
            if tipos_filhos[1] != 'int':
                raise Exception(
                    "Erro semântico: o expoente da potência deve ser do tipo int.")
            no['tipo'] = tipos_filhos[0]
        elif op in ['>', '<', '>=', '<=', '==', '!=']:
            if tipos_filhos[0] != tipos_filhos[1]:
                if not (tipos_filhos[0] in ['int', 'real'] and tipos_filhos[1] in ['int', 'real']):
                    raise Exception(
                        f"Erro semântico: tipos incompatíveis para o operador '{op}'.")
            no['tipo'] = 'boolean'
        elif op == '|':
            if any(t not in ['int', 'real'] for t in tipos_filhos):
                raise Exception(
                    f"Erro semântico: o operador '{op}' exige operandos numéricos.")
            no['tipo'] = 'real'
        else:
            raise Exception(f"Erro semântico: operador desconhecido '{op}'.")
        return no

    def visitar_numero(self, no):
        if '.' in no['value']:
            no['tipo'] = 'real'
        else:
            no['tipo'] = 'int'
        return no

    def visitar_memoria(self, no):
        no['tipo'] = self.tabela_simbolos.usar(no['value'])
        return no

    def visitar_mem_store_command(self, no):
        filho_atribuido = self.visitar(no['children'][0])
        no['children'][0] = filho_atribuido
        tipo_valor = filho_atribuido['tipo']
        self.tabela_simbolos.declarar(no['value'], tipo_valor)
        no['tipo'] = None
        return no

    def visitar_if(self, no):
        filhos_atribuidos = [self.visitar(filho) for filho in no['children']]
        no['children'] = filhos_atribuidos
        cond_tipo = filhos_atribuidos[0]['tipo']
        if cond_tipo != 'boolean':
            raise Exception(
                "Erro semântico: a condição do IF deve ser booleana.")
        no['tipo'] = None
        return no


def analisar(arvore, output_filename):
    analisador = AnalisadorSemantico(arvore)
    analisador.analisar(output_filename)
    gerar_assembly(analisador.arvore_atribuida, output_filename)


def gerar_assembly(arvore_atribuida, output_filename):
    codegen = CodeGenerator(arvore_atribuida)
    codigo = codegen.gerar()
    with open(f'fase1_lexico/codigo_arduino_{output_filename}.s', 'w') as f:
        f.write(codigo)


class CodeGenerator:
    def __init__(self, arvore):
        self.arvore = arvore
        self.data_section = ".data\n"
        self.text_section = ".text\n.global main\n\nmain:\n"
        self.memoria = {}
        self.resultados_por_linha = []
        self.label_count = 0

    def gerar(self):
        for no in self.arvore:
            self.gerar_no(no)
            if no['type'] == 'EXPRESSAO':
                result_mem = f"result_{len(self.resultados_por_linha)}"
                self.data_section += f"{result_mem}: .byte 2\n"
                self.text_section += f"    pop r16\n"
                self.text_section += f"    sts {result_mem}, r16\n"
                self.resultados_por_linha.append(result_mem)
        return self.data_section + "\n" + self.text_section

    def gerar_no(self, no):
        metodo = f'gerar_{no["type"].lower()}'
        if hasattr(self, metodo):
            return getattr(self, metodo)(no)
        else:
            for filho in no['children']:
                self.gerar_no(filho)

    def gerar_expressao(self, no):
        for filho in no['children']:
            self.gerar_no(filho)

        self.text_section += f"    pop r17\n"
        self.text_section += f"    pop r16\n"
        op = no['value']
        if op == '+':
            self.text_section += f"    add r16, r17\n"
        elif op == '-':
            self.text_section += f"    sub r16, r17\n"
        elif op == '*':
            self.text_section += f"    mul r16, r17\n"
        elif op == '/':
            self.text_section += f"    sdiv r16, r17\n"
        elif op == '%':
            self.text_section += f"    sdiv r16, r17\n"
            self.text_section += f"    muls r17, r16\n"
            self.text_section += f"    sub r16, r1\n"
        elif op == '^':
            self.text_section += f"    mov r18, r16\n"
            self.text_section += f"    mov r19, r17\n"
            self.text_section += f"    ldi r16, 1\n"
            self.text_section += f"power_loop_{self.label_count}:\n"
            self.text_section += f"    cp r19, r16\n"
            self.text_section += f"    brlt power_end_{self.label_count}\n"
            self.text_section += f"    mul r16, r18\n"
            self.text_section += f"    inc r19\n"
            self.text_section += f"    rjmp power_loop_{self.label_count}\n"
            self.text_section += f"power_end_{self.label_count}:\n"
            self.label_count += 1
        elif op in ['>', '<', '>=', '<=', '==', '!=']:
            self.text_section += f"    cp r16, r17\n"
            # This is a simplification, real comparison is more complex
            self.text_section += f"    ldi r16, 1\n"

        self.text_section += f"    push r16\n"

    def gerar_numero(self, no):
        self.text_section += f"    ldi r16, {int(float(no['value']))}\n"
        self.text_section += f"    push r16\n"

    def gerar_memoria(self, no):
        if no['value'] not in self.memoria:
            self.data_section += f"{no['value']}: .byte 2\n"
            self.memoria[no['value']] = 0
        self.text_section += f"    lds r16, {no['value']}\n"
        self.text_section += f"    push r16\n"

    def gerar_mem_store_command(self, no):
        self.gerar_no(no['children'][0])
        mem_name = no['value']
        if mem_name not in self.memoria:
            self.data_section += f"{mem_name}: .byte 2\n"
            self.memoria[mem_name] = 0
        self.text_section += f"    pop r16\n"
        self.text_section += f"    sts {mem_name}, r16\n"

    def gerar_res_command(self, no):
        res_index = int(no['value'])
        if res_index < len(self.resultados_por_linha):
            result_mem = self.resultados_por_linha[res_index]
            self.text_section += f"    lds r16, {result_mem}\n"
            self.text_section += f"    push r16\n"
        else:
            raise Exception(
                f"Erro de semântica: índice de resultado inválido {res_index}")

    def gerar_if(self, no):
        else_label = f"else_{self.label_count}"
        endif_label = f"endif_{self.label_count}"
        self.label_count += 1

        # Condition
        self.gerar_no(no['children'][0])
        self.text_section += f"    pop r16\n"
        self.text_section += f"    cpi r16, 0\n"
        self.text_section += f"    breq {else_label}\n"

        # True branch
        self.gerar_no(no['children'][1])
        self.text_section += f"    rjmp {endif_label}\n"

        # False branch
        self.text_section += f"{else_label}:\n"
        self.gerar_no(no['children'][2])

        self.text_section += f"{endif_label}:\n"


def ler_arvore_sintatica():
    with open('fase2_sintatico/arvore_sintatica.json', 'r') as f:
        return json.load(f)
