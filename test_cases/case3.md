### Input:
```
S->ASA|aB
A->B|S
B->b|epsilon
```
### Output:
```
----Initial Grammar----
Start Variable: S
Non-terminals: {S, A, B}
Terminals: {a, b}
Rules:
S -> A S A
S -> a B
A -> B
A -> S
B -> b
B -> epsilon

----Grammar after introducing a new start variable----
Start Variable: S_0
Non-terminals: {S, A, B, S_0}
Terminals: {a, b}
Rules:
S -> A S A
S -> a B
A -> B
A -> S
B -> b
B -> epsilon
S_0 -> S

----Grammar after removing epsilon productions----
Start Variable: S_0
Non-terminals: {S, A, B, S_0}
Terminals: {a, b}
Rules:
S -> A S A
S -> S A
S -> A S
S -> S
S -> a B
S -> a
A -> B
A -> S
B -> b
S_0 -> S

----Grammar after removing unit productions----
Start Variable: S_0
Non-terminals: {S, A, B, S_0}
Terminals: {a, b}
Rules:
S -> A S A
S -> S A
S -> A S
S -> a B
S -> a
A -> A S A
A -> S A
A -> A S
A -> a B
A -> a
A -> b
B -> b
S_0 -> A S A
S_0 -> S A
S_0 -> A S
S_0 -> a B
S_0 -> a

----Grammar after removing useless variables----
Start Variable: S_0
Non-terminals: {S_0, B, S, A}
Terminals: {a, b}
Rules:
S_0 -> A S A
S_0 -> S A
S_0 -> A S
S_0 -> a B
S_0 -> a
B -> b
S -> A S A
S -> S A
S -> A S
S -> a B
S -> a
A -> A S A
A -> S A
A -> A S
A -> a B
A -> a
A -> b

----Grammar after replacing terminals----
Start Variable: S_0
Non-terminals: {S_0, B, S, A, T_a}
Terminals: {a, b}
Rules:
S_0 -> A S A
S_0 -> S A
S_0 -> A S
S_0 -> T_a B
S_0 -> a
B -> b
S -> A S A
S -> S A
S -> A S
S -> T_a B
S -> a
A -> A S A
A -> S A
A -> A S
A -> T_a B
A -> a
A -> b
T_a -> a

----Grammar after breaking productions----
Start Variable: S_0
Non-terminals: {S_0, B, S, A, T_a, X_1, X_2, X_3}
Terminals: {a, b}
Rules:
S_0 -> A X_1
S_0 -> S A
S_0 -> A S
S_0 -> T_a B
S_0 -> a
B -> b
S -> A X_2
S -> S A
S -> A S
S -> T_a B
S -> a
A -> A X_3
A -> S A
A -> A S
A -> T_a B
A -> a
A -> b
T_a -> a
X_1 -> S A
X_2 -> S A
X_3 -> S A

Valid CNF.
```
