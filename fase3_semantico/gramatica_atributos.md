# Gramática de Atributos

## Atributos

- **tipo**: Tipo do nó (int, real, boolean)
- **valor**: Valor do nó (para constantes)
- **inicializada**: Status de inicialização de memória (boolean)
- **escopo**: Escopo da variável

## Tipos de Atributos

- **Sintetizado**: Calculado a partir dos filhos.
- **Herdado**: Recebido do pai ou irmãos.

## Regras Semânticas

### Expressões Aritméticas

- **Regra**: `E -> E1 OP E2`
- **Semântica**:
  - `E.tipo` = `result_type(E1.tipo, E2.tipo, OP)`
  - Se `E1.tipo` ou `E2.tipo` for `real`, `E.tipo` é `real`.
  - Se `OP` for `/` ou `%`, `E1.tipo` e `E2.tipo` devem ser `int`.
  - Se `OP` for `^`, `E2.tipo` deve ser `int`.

### Expressões Relacionais

- **Regra**: `E -> E1 OP_REL E2`
- **Semântica**:
  - `E.tipo` = `boolean`
  - `E1.tipo` e `E2.tipo` devem ser compatíveis.

### Comandos de Memória

- **Regra**: `(V MEM)`
- **Semântica**:
  - `MEM.tipo` = `V.tipo`
  - `MEM.inicializada` = `true`

- **Regra**: `(MEM)`
- **Semântica**:
  - `MEM.inicializada` deve ser `true`.

### Estruturas de Controle

- **Regra**: `(IF cond E_true E_false)`
- **Semântica**:
  - `cond.tipo` deve ser `boolean`.
  - `E_true.tipo` e `E_false.tipo` devem ser compatíveis.

- **Regra**: `(WHILE init cond inc body)`
- **Semântica**:
  - `cond.tipo` deve ser `boolean`.
