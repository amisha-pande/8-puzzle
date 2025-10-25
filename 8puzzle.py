# Name: Amisha Pande
# Student Number: 0772083
# Description: Solves 8-puzzle using A* with four heuristics: h1, h2, h3, and h4

import heapq 
import time  
import tracemalloc  
import random 
import copy  

# Goal state of the 8-puzzle
GOAL_STATE = [[1,2,3],[4,5,6],[7,8,0]]

# Movement directions for blank tile (0)
DIRECTIONS = {
    'Up': (-1, 0),
    'Down': (1, 0),
    'Left': (0, -1),
    'Right': (0, 1)
}

# h1: Number of misplaced tiles
# Counts how many tiles are in the wrong position 
def misplaced_tiles(state):
    return sum(
        1 for i in range(3) for j in range(3)
        if state[i][j] != 0 and state[i][j] != GOAL_STATE[i][j]
    )

# h2: Manhattan distance heuristic
# Sum of vertical and horizontal distances for each tile from its goal
def manhattan_distance(state):
    distance = 0
    for i in range(3):
        for j in range(3):
            value = state[i][j]
            if value != 0:
                goal_x = (value - 1) // 3
                goal_y = (value - 1) % 3
                distance += abs(goal_x - i) + abs(goal_y - j)
    return distance

# h3: Weighted Manhattan distance
# Same as h2 but tiles farther than 2 moves are penalized more
def weighted_manhattan(state):
    total = 0
    for i in range(3):
        for j in range(3):
            value = state[i][j]
            if value != 0:
                goal_x = (value - 1) // 3
                goal_y = (value - 1) % 3
                dist = abs(goal_x - i) + abs(goal_y - j)
                total += dist if dist <= 2 else dist * 1.5  
    return int(total)

# h4: Maximum of h1, h2, and h3
# Ensures best estimate at each step by taking the most informative heuristic
def max_heuristic(state):
    return max(misplaced_tiles(state), manhattan_distance(state), weighted_manhattan(state))

# Check if a state is the goal

def is_goal(state):
    return state == GOAL_STATE

# Find the location of the blank (0) tile

def get_blank_position(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j

# Generate all valid moves from current state by moving the blank in allowed directions

def generate_moves(state):
    i, j = get_blank_position(state)
    for direction, (di, dj) in DIRECTIONS.items():
        ni, nj = i + di, j + dj
        if 0 <= ni < 3 and 0 <= nj < 3:
            new_state = copy.deepcopy(state)
            new_state[i][j], new_state[ni][nj] = new_state[ni][nj], new_state[i][j]
            yield new_state

# Returns the cost and total number of nodes generated

def a_star(initial, heuristic_fn):
    visited = set() 
    heap = []  
    node_count = 0

    def serialize(state):
        return str(state)  
    g_cost = 0
    h_cost = heuristic_fn(initial)
    heapq.heappush(heap, (g_cost + h_cost, g_cost, initial))

    while heap:
        f, g, state = heapq.heappop(heap)
        state_serial = serialize(state)

        if state_serial in visited:
            continue
        visited.add(state_serial)

        if is_goal(state):
            return g, node_count  

        for next_state in generate_moves(state):
            node_count += 1
            next_g = g + 1
            next_h = heuristic_fn(next_state)
            heapq.heappush(heap, (next_g + next_h, next_g, next_state))

    return -1, node_count  

# Runs all 4 heuristics on a given puzzle state and prints metrics

def run_all_heuristics(initial):
    heuristics = [
        ("h1 (Misplaced Tiles)", misplaced_tiles),
        ("h2 (Manhattan Distance)", manhattan_distance),
        ("h3 (Weighted Manhattan)", weighted_manhattan),
        ("h4 = max(h1, h2, h3)", max_heuristic)
    ]

    print("Initial State:")
    for row in initial:
        print(row)

    print("\nInitial Heuristic Values:")
    for name, fn in heuristics:
        print(f"{name}: {fn(initial)}")

    print("\nPerformance Metrics:")
    for name, fn in heuristics:
        tracemalloc.start()  
        start = time.time()  
        cost, nodes = a_star(initial, fn)
        end = time.time()  
        _, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()  
        print(f"\n{name}")
        print(f"Time: {end - start:.4f} seconds")
        print(f"Nodes generated: {nodes}")
        print(f"Peak memory: {peak / 1024:.2f} KB")

# Generate a valid random 8-puzzle configuration

def generate_random_puzzle():
    nums = list(range(9))
    random.shuffle(nums)
    return [nums[i:i+3] for i in range(0, 9, 3)]

# Main execution block (manual or random input)
if __name__ == '__main__':
    try:
        print("Choose input method:\n1. Manual\n2. Random")
        choice = input("Enter 1 or 2: ").strip()
    except:
        print("\nInput not supported. Defaulting to random puzzle.\n")
        choice = '2'

    if choice == '1':
        state = []
        print("\nEnter your puzzle row by row. Use 0 for the blank tile.")
        for i in range(3):
            row = input(f"Row {i+1} (3 space-separated numbers): ").strip().split()
            state.append([int(x) for x in row])
    else:
        print("\nUsing randomly generated puzzle.\n")
        state = generate_random_puzzle()

    run_all_heuristics(state)
