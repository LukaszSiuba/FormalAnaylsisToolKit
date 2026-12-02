### Input:
```
S->0A1
A->B | 0
B->epsilon
```
### Output:
```
----Initial Grammar----
Start Variable: S
Non-terminals: {S, A, B}
Terminals: {0, 1}
Rules:
S -> 0 A 1
A -> B
A -> 0
B -> epsilon

----Grammar after introducing a new start variable----
Start Variable: S
Non-terminals: {S, A, B}
Terminals: {0, 1}
Rules:
S -> 0 A 1
A -> B
A -> 0
B -> epsilon

----Grammar after removing epsilon productions----
Start Variable: S
Non-terminals: {S, A, B}
Terminals: {0, 1}
Rules:
S -> 0 A 1
S -> 0 1
A -> B
A -> 0

----Grammar after removing unit productions----
Start Variable: S
Non-terminals: {S, A, B}
Terminals: {0, 1}
Rules:
S -> 0 A 1
S -> 0 1
A -> 0

----Grammar after removing useless variables----
Start Variable: S
Non-terminals: {S, A}
Terminals: {0, 1}
Rules:
S -> 0 A 1
S -> 0 1
A -> 0

----Grammar after replacing terminals----
Start Variable: S
Non-terminals: {S, A, T_0, T_1}
Terminals: {0, 1}
Rules:
S -> T_0 A T_1
S -> T_0 T_1
A -> 0
T_0 -> 0
T_1 -> 1

----Grammar after breaking productions----
Start Variable: S
Non-terminals: {S, A, T_0, T_1, X_1}
Terminals: {0, 1}
Rules:
S -> T_0 X_1
S -> T_0 T_1
A -> 0
T_0 -> 0
T_1 -> 1
X_1 -> A T_1

Valid CNF.
```
