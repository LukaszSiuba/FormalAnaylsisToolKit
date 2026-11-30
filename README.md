# FormalAnaylsisToolKit
ICSI-409 Final Team Project
Group 1: Lukasz Siuba, Jason Mauro, Samuel Nava, Jacob Brewer

## Instructions for running the script and expected input format
    To run the script, use the following command:
    python converter.py <input_file>

    The following is an example for cfg1.txt:
    python converter.py cfg1.txt

    The input file should contain the context-free grammar in the following format:
    - Each line represents a production rule.
    - The left-hand side of the rule is a single non-terminal.
    - The right-hand side of the rule is a list of terminals and non-terminals separated by '|'.
    - Epsilon productions are represented by 'epsilon'.

    There are four example input files provided, that showcase the expected grammar input format


### Project Structure
```
FormalAnaylsisToolKit/
|- converter.py          # Main script for converting CFG to CNF
|- cfg1.txt              # CFG with epsilon and unit productions 
|- cfg2.txt              # CFG with useless variables
|- cfg3.txt              # CFG with epsilon, unit productions, and useless variables
|- cfg4.txt              # CFG with unit productions
|- README.md             
```


