import random
import math

N = 8

# Calculate the number of attacking queen pairs
def conflicts(state):
    count = 0

    for i in range(N):
        for j in range(i + 1, N):

            # Same row or same diagonal
            if state[i] == state[j] or \
               abs(state[i] - state[j]) == abs(i - j):
                count += 1

    return count


# Generate a neighbouring state
def get_neighbour(state):

    new_state = state.copy()

    # Select a random queen
    col = random.randrange(N)

    # Move it to a random row
    new_state[col] = random.randrange(N)

    return new_state


def simulated_annealing():

    # Generate initial random arrangement
    state = [random.randrange(N) for i in range(N)]

    T = 100
    cooling_rate = 0.99

    while T > 0.001:

        current_cost = conflicts(state)

        # Check if solution is found
        if current_cost == 0:
            return state

        # Generate a new arrangement
        new_state = get_neighbour(state)

        new_cost = conflicts(new_state)

        delta = new_cost - current_cost

        # Accept better or equally good state
        if delta <= 0:
            state = new_state

        # Sometimes accept worse state
        elif random.random() < math.exp(-delta / T):
            state = new_state

        # Reduce temperature
        T = T * cooling_rate

    return state


# Display chessboard
def print_board(state):

    for row in range(N):
        for col in range(N):

            if state[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")

        print()


# Main program
solution = simulated_annealing()

# Retry if the algorithm fails to find a solution
while conflicts(solution) != 0:
    solution = simulated_annealing()

print("Solution:", solution)
print("Conflicts:", conflicts(solution))

print_board(solution)
