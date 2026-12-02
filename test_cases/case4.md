### Input:
```
S->A|AB
A->B|a
B->b
```
### Output:
```
----Initial Grammar----
Start Variable: S
Non-terminals: {S, A, B}
Terminals: {a, b}
Rules:
S -> A
S -> A B
A -> B
A -> a
B -> b

----Grammar after introducing a new start variable----
Start Variable: S
Non-terminals: {S, A, B}
Terminals: {a, b}
Rules:
S -> A
S -> A B
A -> B
A -> a
B -> b

----Grammar after removing epsilon productions----
Start Variable: S
Non-terminals: {S, A, B}
Terminals: {a, b}
Rules:
S -> A
S -> A B
A -> B
A -> a
B -> b

----Grammar after removing unit productions----
Start Variable: S
Non-terminals: {S, A, B}
Terminals: {a, b}
Rules:
S -> A B
S -> a
S -> b
A -> a
A -> b
B -> b

----Grammar after removing useless variables----
Start Variable: S
Non-terminals: {S, B, A}
Terminals: {a, b}
Rules:
S -> A B
S -> a
S -> b
B -> b
A -> a
A -> b

----Grammar after replacing terminals----
Start Variable: S
Non-terminals: {S, B, A}
Terminals: {a, b}
Rules:
S -> A B
S -> a
S -> b
B -> b
A -> a
A -> b

----Grammar after breaking productions----
Start Variable: S
Non-terminals: {S, B, A}
Terminals: {a, b}
Rules:
S -> A B
S -> a
S -> b
B -> b
A -> a
A -> b

Valid CNF.
```
