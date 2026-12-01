# FormalAnaylsisToolKit
ICSI-409 Final Team Project
Group 1: Lukasz Siuba, Jason Mauro, Samuel Nava, Jacob Brewer

## Run the converter

Run this command from the project directory. Replace `cfg1.txt` with the path to your grammar file.

```sh
python3 converter.py cfg1.txt
```

## Grammar input format

- Write one rule line per nonterminal in the form `A -> production | alternative`. Use `|` to put all alternatives for that nonterminal on the same line.
- The left-hand side of the first rule is the start symbol. The parser skips blank lines, and the file must contain at least one rule.
- Use uppercase letters `A` through `Z` for nonterminals. Every nonterminal on a right-hand side needs a rule line somewhere in the file.
- Use lowercase letters `a` through `z` and digits `0` through `9` for terminals. Write symbols next to each other within an alternative, as in `0A1`. Spaces around `->` and `|` are allowed.
- Write `epsilon` as a complete alternative for the empty string. Every alternative must contain symbols or `epsilon`.

## Project structure

```
FormalAnaylsisToolKit/
|- converter.py          # Main script for converting CFG to CNF
|- cfg1.txt              # CFG with epsilon and unit productions 
|- cfg2.txt              # CFG with a recursive start and epsilon productions
|- cfg3.txt              # CFG with a recursive start, epsilon, and unit productions
|- cfg4.txt              # CFG with unit productions
|- README.md             
```


