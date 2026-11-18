'''
This script converts a context free grammer to Chomsky Normal Form.
The team members include:
    -Lukasz Siuba
    -Jason Mauro
    -Samuel Nava
    -Jacob {lastname}
'''
#Let the empty string be denoted as 'e'
cfg_grammers = {
    "Grammar 1" : {
        "S" : ["aSb", "bY", "Ya"],
        "Y" : ["bY","aY","e"]
    },
    "Grammar 2" : {
        "S" : ["aA", "bB"],
        "A" : ["B", "S"],
        "B" : ["b", "e"]
    },
    "Grammar 3" : {
        "S" : ["aSb", "e"],
    }
}
cur_grammar = cfg_grammers["Grammar 1"]

def display_grammer(grammar):
    for nonterminal, productions in grammar.items():
        variables = set(grammar.keys())
        print(f"{nonterminal} -> {' | '.join(productions)}")
    print(f"Variables: {', '.join(variables)}")
display_grammer(cur_grammar)
    