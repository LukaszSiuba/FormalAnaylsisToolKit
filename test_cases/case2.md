### Input:
```
S->aSb|bY|Ya
Y->bY|aY|epsilon
```
### Output:
```
----Initial Grammar----
Start Variable: S
Non-terminals: {S, Y}
Terminals: {a, b}
Rules:
S -> a S b
S -> b Y
S -> Y a
Y -> b Y
Y -> a Y
Y -> epsilon

----Grammar after introducing a new start variable----
Start Variable: S_0
Non-terminals: {S, Y, S_0}
Terminals: {a, b}
Rules:
S -> a S b
S -> b Y
S -> Y a
Y -> b Y
Y -> a Y
Y -> epsilon
S_0 -> S

----Grammar after removing epsilon productions----
Start Variable: S_0
Non-terminals: {S, Y, S_0}
Terminals: {a, b}
Rules:
S -> a S b
S -> b Y
S -> b
S -> Y a
S -> a
Y -> b Y
Y -> b
Y -> a Y
Y -> a
S_0 -> S

----Grammar after removing unit productions----
Start Variable: S_0
Non-terminals: {S, Y, S_0}
Terminals: {a, b}
Rules:
S -> a S b
S -> b Y
S -> b
S -> Y a
S -> a
Y -> b Y
Y -> b
Y -> a Y
Y -> a
S_0 -> a S b
S_0 -> b Y
S_0 -> b
S_0 -> Y a
S_0 -> a

----Grammar after removing useless variables----
Start Variable: S_0
Non-terminals: {S_0, Y, S}
Terminals: {a, b}
Rules:
S_0 -> a S b
S_0 -> b Y
S_0 -> b
S_0 -> Y a
S_0 -> a
Y -> b Y
Y -> b
Y -> a Y
Y -> a
S -> a S b
S -> b Y
S -> b
S -> Y a
S -> a

----Grammar after replacing terminals----
Start Variable: S_0
Non-terminals: {S_0, Y, S, T_a, T_b}
Terminals: {a, b}
Rules:
S_0 -> T_a S T_b
S_0 -> T_b Y
S_0 -> b
S_0 -> Y T_a
S_0 -> a
Y -> T_b Y
Y -> b
Y -> T_a Y
Y -> a
S -> T_a S T_b
S -> T_b Y
S -> b
S -> Y T_a
S -> a
T_a -> a
T_b -> b

----Grammar after breaking productions----
Start Variable: S_0
Non-terminals: {S_0, Y, S, T_a, T_b, X_1, X_2}
Terminals: {a, b}
Rules:
S_0 -> T_a X_1
S_0 -> T_b Y
S_0 -> b
S_0 -> Y T_a
S_0 -> a
Y -> T_b Y
Y -> b
Y -> T_a Y
Y -> a
S -> T_a X_2
S -> T_b Y
S -> b
S -> Y T_a
S -> a
T_a -> a
T_b -> b
X_1 -> S T_b
X_2 -> S T_b

Valid CNF.
```
