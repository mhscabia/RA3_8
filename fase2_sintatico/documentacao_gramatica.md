# Documentação da Gramática

## Gramática Formal

```
P -> S+
S -> E | C | T
E -> ( O O OP )
O -> num | mem | E
OP -> + | - | * | / | % | ^ | | | R
R -> > | < | >= | <= | == | !=
C -> RC | MSC | MLC
RC -> ( num RES )
MSC -> ( num mem )
MLC -> ( mem )
T -> I | W
I -> ( IF E E E )
W -> ( WHILE E E E E )
```

## Conjuntos FIRST

- **FIRST(P)** = { `(` }
- **FIRST(S)** = { `(` }
- **FIRST(E)** = { `(` }
- **FIRST(O)** = { `num`, `mem`, `(` }
- **FIRST(OP)** = { `+`, `-`, `*`, `/`, `%`, `^`, `|`, `>`, `<`, `>=`, `<=`, `==`, `!=` }
- **FIRST(R)** = { `>`, `<`, `>=`, `<=`, `==`, `!=` }
- **FIRST(C)** = { `(` }
- **FIRST(RC)** = { `(` }
- **FIRST(MSC)** = { `(` }
- **FIRST(MLC)** = { `(` }
- **FIRST(T)** = { `(` }
- **FIRST(I)** = { `(` }
- **FIRST(W)** = { `(` }

## Conjuntos FOLLOW

- **FOLLOW(P)** = { `$` }
- **FOLLOW(S)** = { `(`, `$` }
- **FOLLOW(E)** = { `)`, `(`, `num`, `mem` }
- **FOLLOW(O)** = { `(`, `num`, `mem`, `+`, `-`, `*`, `/`, `%`, `^`, `|`, `>`, `<`, `>=`, `<=`, `==`, `!=` }
- **FOLLOW(OP)** = { `)` }
- **FOLLOW(R)** = { `)` }
- **FOLLOW(C)** = { `(`, `$` }
- **FOLLOW(RC)** = { `(`, `$` }
- **FOLLOW(MSC)** = { `(`, `$` }
- **FOLLOW(MLC)** = { `(`, `$` }
- **FOLLOW(T)** = { `(`, `$` }
- **FOLLOW(I)** = { `(`, `$` }
- **FOLLOW(W)** = { `(`, `$` }

## Tabela de Análise LL(1)

(A ser preenchida)
