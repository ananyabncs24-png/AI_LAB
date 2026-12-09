from itertools import product

# Implication operation: P -> Q
def implies(p, q):
    return not p or q


# Define the knowledge base
def knowledge_base(model):

    P = model['P']
    Q = model['Q']
    R = model['R']

    return P and implies(P, Q) and implies(Q, R)


# Check whether KB entails the query
def entails(symbols, query):

    # Generate all possible truth assignments
    for values in product([False, True], repeat=len(symbols)):

        # Create a model
        model = dict(zip(symbols, values))

        # Check models where KB is true
        if knowledge_base(model):

            # If query is false, entailment fails
            if not query(model):
                return False

    return True


# Define propositional symbols
symbols = ['P', 'Q', 'R']

# Define the query
def query(model):
    return model['R']


# Check entailment
if entails(symbols, query):
    print("Knowledge base entails the query")
else:
    print("Knowledge base does not entail the query")
