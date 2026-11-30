#CFG to CNF converter
import sys
import re

import heapq

'''
ICSI409-Formal Methods and Models (5572)
Context-Free Grammar (CFG) to Chomsky Normal Form (CNF) Converter

This script reads a context-free grammar (CFG) from a file and transforms it into Chomsky Normal Form (CNF). The transformation process involves several steps, including:
1. Introducing a new start variable if the original start variable appears on the right-hand side of any production.
2. Removing epsilon productions.
3. Eliminating unit productions (productions of the form A -> B).
4. Removing useless variables (variables that do not contribute to generating terminal strings).
5. Replacing terminals in productions of length greater than one with new variables.
6. Breaking down productions with more than two variables into binary productions.
7. Displaying the final grammar in CNF format.

Group 1:
Lukasz Siuba,
Jason Mauro,
Samuel Nava,
Jacob Brewer
'''
class Grammar:
    def __init__(self, filepath):
        self.seen_variables, self.alphabet, self.rules, self.start_variable = self.parse_grammar(filepath)

    @staticmethod
    def parse_grammar(filepath):
        with open(filepath, 'r') as file:
            rules = dict()
            start_variable = ""
            variables = set()
            alphabet = re.compile(r"[a-z0-9]")
            variable_pattern = re.compile(r"[A-Z]")

            seen_variables = set()

            rule_lines = []

            for line in file:
                line = line.strip()
                if not line:
                    continue
                # split the production rule
                lhs, rhs = line.split('->')
                lhs = lhs.strip()
                rhs = rhs.strip()

                if not lhs:
                    print("Missing Variable on the left hand side of a production rule:")
                    print(line)
                    sys.exit(1)
                if not rhs:
                    print("Missing production on the left hand side of a production rule:")
                    print(line)
                    sys.exit(1)

                if not start_variable:
                    start_variable = lhs

                if lhs in seen_variables:
                    print("Production rule for symbol lhs has already been defined")
                    print(line)
                    sys.exit(1)

                if not variable_pattern.fullmatch(lhs):
                    print("Non-terminals/Variables must only be 1 character long and A-Z")
                    print(line)
                    sys.exit(1)

                # Add variable to seen
                seen_variables.add(lhs)

                # Add the line to the rules
                rule_lines.append((lhs, rhs))

            seen_terminals = set()

            # validate each production rule in the grammar
            for lhs, rhs in rule_lines:
                productions = []

                # Add each production split by '|'
                for production in rhs.split('|'):
                    production = production.strip() #Strip whitespace from the production.
                    if not production:
                        print("Terminal or Variable is required for right hand side rule")
                        print(line)
                        sys.exit(1)
                    if production == "epsilon":
                        rule = ()
                    else:
                        valid = True
                        for c in production:
                            if alphabet.search(c):
                                seen_terminals.add(c)
                                continue
                            elif variable_pattern.fullmatch(c):
                                if c not in seen_variables:
                                    valid = False
                                    print(f"Invalid variable production rule: {c}")
                            else:
                                valid = False
                                print(f"Symbol '{c}' is not part of the alphabet or a valid symbol")

                        if not valid:
                            sys.exit(1)
                        rule = tuple(production)

                    if rule not in productions:
                        productions.append(rule)

                rules[lhs] = productions

        return seen_variables, seen_terminals, rules, start_variable

    #Displays the grammar in G =(V, Sigma, R, S) format
    def display_grammar(self, transformation_step):
        print(f"\n----{transformation_step}----")
        print(f"Start Variable: {self.start_variable}")
        print(f"Non-terminals: {{{', '.join(self.rules.keys())}}}")
        print(f"Terminals: {{{', '.join(sorted(self.alphabet))}}}")
        #Get the rules
        print("Rules:")
        for lhs, rhs_list in (self.rules.items()):
            for rhs in rhs_list:
                #If the rhs is empty, represent it as epsilon.
                rhs_str = 'epsilon' if not rhs else ' '.join(rhs)
                print(f"{lhs} -> {rhs_str}")

    # Step 2, replace the start variable with a new one if it is present in a production 
    def new_start_variable(self):
        old_start = self.start_variable

        # Check if any production has the old start variable
        appears_in_production = any(
                old_start in production
                for productions in self.rules.values()
                for production in productions
        )

        # If so, we create a new start variable S_0
        if appears_in_production:
            new_start = "S_0"
            self.rules[new_start] = [(old_start,)]

            self.start_variable = new_start


    #For e-closure, a non-terminal symbvol is a nullable variable if there is a production A -> epsiloin, or derivation leads to epsilon.
    def find_nullable(self):
        nullable = set()
        while True:
            new_nullable = set()
            for lhs, rhs_list in self.rules.items():
                for rhs in rhs_list:
                    #If all symbols in the production are nullable, add the variable to the new_nullable set.
                    if all(symbol in nullable for symbol in rhs):
                        new_nullable.add(lhs)

            if not new_nullable - nullable: #If no new nullable variables were found, break the loop.
                break
            nullable.update(new_nullable) #Add the new nullable variables to the nullable set.
        return nullable

    # Step 3. Remove epsilon productions
    def remove_epsilon_productions(self):
        updated_rules = {}
        nullable_variables = self.find_nullable() 
        #Loop over each rule in the grammar and check if the productions contain nullable variables.
        for lhs, rhs_list in self.rules.items():
            updated_rules[lhs] = []
            for rhs in rhs_list:
                #If the production is epsilon, we can skip it as we will handle it later.
                if not rhs:
                    continue
                #Get all combinations of the production by removing nullable variables.
                combinations = [[]]
                for symbol in rhs:
                    if symbol in nullable_variables:
                        #If the symbol is nullable, we can either include it or not include it in the production.
                        combinations = [combination + [symbol] for combination in combinations] + combinations
                    else:
                        #If the symbol is not nullable, we must include it in the production.
                        combinations = [combination + [symbol] for combination in combinations]
                for combination in combinations:
                    #If our combination is not empty, we can add it to the list of rules for that variable.
                    if combination != []:
                        rule = tuple(combination)
                        if rule not in updated_rules[lhs]:
                            updated_rules[lhs].append(rule)

        #If the start variable is nullable, we need to add a new production S -> epsilon.
        if self.start_variable in nullable_variables:
            updated_rules[self.start_variable].append(())
        self.rules = updated_rules

    #Step 4. Remove unit productions
    def remove_unit_productions(self):
        updated_rules = {}

        # For eaech rule we look at productions and do dfs for each to resolve each unit production
        for lhs in self.rules:
            productions = []
            visited = {lhs}
            pending = [lhs]

            while pending:
                variable = pending.pop()
                for production in self.rules[variable]:
                    if len(production) == 1 and production[0] in self.rules:
                        target = production[0]
                        if target not in visited:
                            visited.add(target)
                            pending.append(target)
                    elif production not in productions:
                        productions.append(production)

            updated_rules[lhs] = productions

        self.rules = updated_rules

    '''
    Symbol useless if does not appear on the rhs of production and it does not take part in the derivation of any any string of terminals.
    '''
    def remove_useless(self):
        generating = set(self.alphabet)

        # Find variables that can derive a string of terminals until no new ones are found
        while True:
            new_generating = set()
            for lhs, rhs_list in self.rules.items():
                for rhs in rhs_list:
                    if all(symbol in generating for symbol in rhs):
                        new_generating.add(lhs)
                        break

            # If nothing new, we stop
            if not new_generating - generating:
                break
            generating.update(new_generating)

        # If the language is empty, the start should have no productions
        if self.start_variable not in generating:
            self.rules = {self.start_variable: []}
            return

        # Use dfs to walk and find all reachable symbols
        updated_rules = {}
        visited = {self.start_variable}
        pending = [self.start_variable]

        while pending:
            lhs = pending.pop()
            updated_rules[lhs] = []
            for rhs in self.rules[lhs]:
                # Skip if a symbol blocks it from generating a terminal string
                if all(symbol in generating for symbol in rhs):
                    updated_rules[lhs].append(rhs)
                    for symbol in rhs:
                        # Visit new variables 
                        if symbol in self.rules and symbol not in visited:
                            visited.add(symbol)
                            pending.append(symbol)

        self.rules = updated_rules

    #Step 6. Replace terminals that occur in productions of length greater than one.
    def replace_terminals(self):
        new_rules = {}
        for lhs, rhs_list in self.rules.items():
            for i, rhs in enumerate(rhs_list):
                # replace all that are greater than 1
                symbols = list(rhs)
                if len(rhs) > 1:
                    for j, symbol in enumerate(symbols):
                        if symbol not in self.rules: #If the symbol is a terminal, we need to replace it with a new variable.
                            new_variable = f"T_{symbol}" #Create a new variable for the terminal.
                            if new_variable not in new_rules:
                                new_rules[new_variable] = [(symbol,)]
                            #Replace the terminal in the production with the new variable.
                            symbols[j] = new_variable
                rhs_list[i] = tuple(symbols)



        # Add the new terminal rules into the production
        for variable, production in new_rules.items():
            self.rules[variable] = production


    count = 1 

    def create_variable(self):
        variable_name = f"X_{Grammar.count}"
        Grammar.count += 1
        return variable_name

    # This will take a production which is longer than 2 and return a list of new productions it made
    def break_down_long_production(self, production):
        production = list(production)

        while len(production) > 2:
            # Remove the last 2 variables
            last = production.pop()
            second_last = production.pop()

            # Generate a new variable
            new_variable = self.create_variable()

            # Create the production_rule (tuple)
            production_rule = (second_last, last)

            # Add it to the new rules
            self.rules[new_variable] = [production_rule]

            # push the new variable back to the production 
            production.append(new_variable)

        return tuple(production)
            
        

    #Step 7. Break productions with more than two variables into binary productions
    def break_productions(self):
        for lhs, rhs_list in list(self.rules.items()):
            for i,rhs in enumerate(rhs_list):
                if len(rhs) > 2:
                    rhs_list[i] = self.break_down_long_production(rhs)


    #Step 8. Display the final Grammar in CNF
    def display_final_grammar(self):
        lhs_is_start = True; lhs_is_terminal = True; rhs_is_length_2 = True
        for lhs, rhs_list in self.rules.items():
            for rhs in rhs_list:
                #If epsilon production.
                if len(rhs) == 0:
                   if lhs != self.start_variable:
                       lhs_is_start = False
                #If terminal production.
                elif len(rhs) == 1:
                    #Check if the symbol on the right hand side is a terminal and that the left hand side is not the start variable.
                    if rhs[0] in self.rules:
                        lhs_is_terminal = False
                #If production of length 2.
                elif len(rhs) == 2:
                    #Check if both symbols on the right hand side are variables and that the left hand side is not the start variable.
                    if rhs[0] not in self.rules or rhs[1] not in self.rules or self.start_variable in rhs:
                        rhs_is_length_2 = False
                #If production of length greater than 2.
                elif len(rhs) > 2:
                    rhs_is_length_2 = False
        if lhs_is_start and lhs_is_terminal and rhs_is_length_2:
            print("\nValid CNF.")
        else:
            print("\nInvalid CNF.")


def transform(filepath):
    # parse and display
    grammar = Grammar(filepath)
    grammar.display_grammar("Initial Grammar")

    # Create new start variable if required
    grammar.new_start_variable()
    grammar.display_grammar("Grammar after introducing a new start variable")

    # Remove epsilon productions
    grammar.remove_epsilon_productions()
    grammar.display_grammar("Grammar after removing epsilon productions")

    # Eliminate unit productions
    grammar.remove_unit_productions()
    grammar.display_grammar("Grammar after removing unit productions")

    # remove useless variables
    grammar.remove_useless()
    grammar.display_grammar( "Grammar after removing useless variables")
    
    # replace terminals
    grammar.replace_terminals()
    grammar.display_grammar("Grammar after replacing terminals")

    # Break down long productions
    grammar.break_productions()
    grammar.display_grammar("Grammar after breaking productions")

    grammar.display_final_grammar()


if __name__ == "__main__":
    filepath = sys.argv[1]
    if not filepath:
        print("Please provide the filepath to the cfg definition")
    transform(filepath)

