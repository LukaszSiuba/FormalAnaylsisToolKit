#CFG to CNF converter
import sys

'''
Need to represent the grammar G = (V, Sigma, R, S)
V is a finite set of strings called the variables/non-terminals
Sigma is a finite set of strings, disjoint from V, called terminals
R is a finite set of rules of the form lhs -> rhs where lhs is in V and
rhs is in (V union Sigma)^*
S is an element of V which is the start variable.

Our input is from /cfg which contains text files representing each individual CFG
'''

def var_rules(rules, lhs, rule):
    if lhs not in rules:
        rules[lhs] = []
    #Prevent duplicate rules from being added to the list of rules for that variable. like b|b
    if rule not in rules[lhs]:
        rules[lhs].append(rule)
    return rules


#For e-closure, a non-terminal symbvol is a nullable variable if there is a production A -> epsiloin, or derivation leads to epsilon.
def find_nullable(rules):
    nullable = set()
    #Loop over the rules and check if any of the productions are epsilon. If so, add the variable to the nullable set.
    for lhs, rhs_list in rules.items():
        for rhs in rhs_list:
            if not rhs: #If the production is empty, it is epsilon.
                nullable.add(lhs)
    #Keep looping until no new nullable variables are found.
    while True:
        new_nullable = set()
        for lhs, rhs_list in rules.items():
            for rhs in rhs_list:
                #If all symbols in the production are nullable, add the variable to the new_nullable set.
                if all(symbol in nullable for symbol in rhs):
                    new_nullable.add(lhs)
        if not new_nullable - nullable: #If no new nullable variables were found, break the loop.
            break
        nullable.update(new_nullable) #Add the new nullable variables to the nullable set.
    return nullable

#Step 1. Read the Gramar
def read_grammar(file_path):
    with open(file_path, 'r') as file:
        start_variable = ""
        rules = {}
        for line in file:
            line = line.strip() #Strip whitespace. 
            # Skip if line is just whitespace
            if not line:
                contine
            #Get the lhs and rhs of the rule i.e. lhs -> rhs
            lhs, rhs = line.split('->')
            #This only applies to if we have like A -> aB
            lhs = lhs.strip() 
            rhs = rhs.strip() 
            start_variable = lhs if start_variable == "" else start_variable #If start_variable is empty, set it to lhs, else keep it as is.
            #Loop over the right hand side of the rule and add each production to the list of rules for that variable.
            for production in rhs.split('|'):
                production = production.strip() #Strip whitespace from the production.
                #If the production is epsilon, represent it with empty list else represent it with a list of the symbols in the production.
                rule = [] if production == 'epsilon' else list(production)
                rules = var_rules(rules, lhs, rule) #Add the production to the list of rules for that variable.
    return start_variable, rules

#Displays the grammar in G =(V, Sigma, R, S) format
def display_grammar(start_variable, rules, transformation_step):
    print(f"\n----{transformation_step}----")
    print(f"Start Variable: {start_variable}")
    print(f"Non-terminals: {{{', '.join(rules.keys())}}}")
    #Get the terminals.
    terminals = set()
    #Loop over the rules on the rhs
    for rhs_list in rules.values():
        for rhs in rhs_list:
            #Loop across each symbol in rhs and if it is not in the rules, it is a terminal. Add it to the set of terminals.
            for symbol in rhs:
                if symbol not in rules: 
                    terminals.add(symbol)
    print(f"Terminals: {{{', '.join(sorted(terminals))}}}")
    #Get the rules
    print("Rules:")
    for lhs, rhs_list in (rules.items()):
        for rhs in rhs_list:
            #If the rhs is empty, represent it as epsilon.
            rhs_str = 'epsilon' if not rhs else ' '.join(rhs)
            print(f"{lhs} -> {rhs_str}")

#Step 2. Introduce a new start variable when needed
def new_start_variable(start_variable, rules):
    new_start = "S_0"
    #Loop over each rule in the grammar and check if the productions contain thew old start variable.
    for rhs in rules.values():
        for production in rhs:
            #If the production contains the old start variable, we need to introduce a new start variable.
            if start_variable in production:
                #The new rule would be S_0 -> S where S_0 is a new start symbol 
                new_rules = {new_start: [[start_variable]]}
                new_rules.update(rules) #Add the new start variable to the rules dictionary.
                return new_start, new_rules
    return start_variable, rules

#Step 3. Remove epsilon productions
def remove_epsilon_productions(start_variable, rules):
    updated_rules = {}
    nullable_variables = find_nullable(rules) #Find the nullable variables in the grammar.
    #Loop over each rule in the grammar and check if the productions contain nullable variables.
    for lhs, rhs_list in rules.items():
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
                   updated_rules = var_rules(updated_rules, lhs, combination)
    #If the start variable is nullable, we need to add a new production S -> epsilon
    if start_variable in nullable_variables:
        updated_rules = var_rules(updated_rules, start_variable, []) #Add the production S -> epsilon to the list of rules for the start variable.
    return start_variable, updated_rules

#Step 4. Remove unit productions
def remove_unit_productions(start_variable, rules):
    updated_rules = {}
    #Loop over each rule in the grammar and check if the productions are unit productions.
    for lhs, rhs_list in rules.items():
        updated_rules[lhs] = []
        for rhs in rhs_list:
            #If the production is a unit production, we need to replace it with the productions of the variable on the right hand side.
            if len(rhs) == 1 and rhs[0] in rules:
                #Get the productions of the variable on the right hand side.
                for new_rhs in rules[rhs[0]]:
                    updated_rules = var_rules(updated_rules, lhs, new_rhs)
            else:
                updated_rules = var_rules(updated_rules, lhs, rhs)
        #Remove the unit production S -> S to prevent recursion if the same variable is on both sides.
        if [lhs] in updated_rules[lhs]:
            updated_rules[lhs].remove([lhs])
    return start_variable, updated_rules

#Step 5. Remove useless variables/symbols
'''
From a youtube video, https://www.youtube.com/watch?v=XnteU4oGMuY

Symbol useless if does not appear on the rhs of production and it does not take part in the derivation of any any string of terminals.
'''
def remove_useless(start_variable, rules):
    while True:
        #Loop through each variable 
        for lhs in list(rules.keys()):
            #Check if the variable is going to be used, i.e. start or rhs of any production.
            is_used = False
            #If the variable is the start variable, it is not useless so mark it as used.
            if lhs == start_variable:
                is_used = True
            else:
                #Loop through each production in the grammar and check if the variable appears on the right hand side of any production.
                for rhs_list in rules.values():
                    for rhs in rhs_list:
                        if lhs in rhs:
                            is_used = True
                            break
                    #If the variable is used, break the loop.
                    if is_used:
                        break
            #If the variable is not used, remove it from the grammar.
            if not is_used:
                del rules[lhs]
                break #break the loop to restart the process as the rules have changed.
        #If no variables were removed in the last iteration, we can break the loop.
        else:
            break
    return start_variable, rules

#Step 6. Replace terminals that occur in productions of length greater than one.
def replace_terminals(start_variable, rules):
    for _, rhs_list in list(rules.items()):
        for _,  rhs in enumerate(rhs_list):
            if len(rhs) > 1:
                for j, symbol in enumerate(rhs):
                    if symbol not in rules: #If the symbol is a terminal, we need to replace it with a new variable.
                        new_variable = f"T_{symbol}" #Create a new variable for the terminal.
                        #Add the new production T_a -> a to the grammar.
                        rules = var_rules(rules, new_variable, [symbol])
                        #Replace the terminal in the production with the new variable.
                        rhs[j] = new_variable
    return start_variable, rules

#Step 7. Break productions with more than two variables into binary productions
def break_productions(start_variable, rules):
    for lhs, rhs_list in list(rules.items()):
        for i, rhs in enumerate(rhs_list):
            if len(rhs) > 2:
                #Create new variables for the productions with more than two variables.
                new_variable = f"X_{lhs}_{i}" #Create a new variable for the production.
                #Add the new production to the grammar.
                rules = var_rules(rules, new_variable, rhs[1:])
                #Replace the production with the new variable.
                rules[lhs][i] = [rhs[0], new_variable]
    return start_variable, rules

#Step 8. Display the final Grammar in CNF
def display_final_grammar(start_variable, rules):
    lhs_is_start = True; lhs_is_terminal = True; rhs_is_length_2 = True
    for lhs, rhs_list in rules.items():
        for rhs in rhs_list:
            #If epsilon production.
            if len(rhs) == 0:
               if lhs != start_variable:
                   lhs_is_start = False
            #If terminal production.
            elif len(rhs) == 1:
                #Check if the symbol on the right hand side is a terminal and that the left hand side is not the start variable.
                if rhs[0] in rules:
                    lhs_is_terminal = False
            #If production of length 2.
            elif len(rhs) == 2:
                #Check if both symbols on the right hand side are variables and that the left hand side is not the start variable.
                if rhs[0] not in rules or rhs[1] not in rules or start_variable in rhs:
                    rhs_is_length_2 = False
            #If production of length greater than 2.
            elif len(rhs) > 2:
                rhs_is_length_2 = False
    if lhs_is_start and lhs_is_terminal and rhs_is_length_2:
        print("\nValid CNF.")
    else:
        print("\nInvalid CNF.")


def transform(filepath):
    start_variable, rules = read_grammar(filepath)
    display_grammar(start_variable, rules, "Initial Grammar")
    start_variable, rules = new_start_variable(start_variable, rules)
    display_grammar(start_variable, rules, "Grammar after introducing a new start variable")
    start_variable, rules = remove_epsilon_productions(start_variable, rules)
    display_grammar(start_variable, rules, "Grammar after removing epsilon productions")
    #Remove unit productions till none are left. (Have to loop through the rules as removing one unit production may create another unit production.)
    for i in range(len(rules)):
        start_variable, rules = remove_unit_productions(start_variable, rules)
    display_grammar(start_variable, rules, "Grammar after removing unit productions")
    start_variable, rules = remove_useless(start_variable, rules)
    display_grammar(start_variable, rules, "Grammar after removing useless variables")
    start_variable, rules = replace_terminals(start_variable, rules)
    display_grammar(start_variable, rules, "Grammar after replacing terminals")
    while any(len(rhs) > 2 for rhs_list in rules.values() for rhs in rhs_list):
        start_variable, rules = break_productions(start_variable, rules)
    display_grammar(start_variable, rules, "Grammar after breaking productions")
    display_final_grammar(start_variable, rules)





if __name__ == "__main__":
    filepath = sys.argv[1]
    if not filepath:
        print("Please provide the filepath to the cfg definition")
    transform(filepath)

