import math
import random

# -----------------------------
# PARAMETERS
# -----------------------------
ROWS = 6
COLS = 6

DECAY_K = 0.08        # how fast oil quality decays
MAX_TIME = 50         # harvesting window

NUM_WORKERS = 4

# -----------------------------
# INITIAL FIELD
# -----------------------------
# each cell has number of roses
field = [[random.randint(5, 15) for _ in range(COLS)] for _ in range(ROWS)]

# track whether harvested
harvested = [[False for _ in range(COLS)] for _ in range(ROWS)]


# -----------------------------
# OIL QUALITY FUNCTION
# -----------------------------
def oil_quality(t):
    return math.exp(-DECAY_K * t)


# -----------------------------
# FIND NEAREST TARGET (GREEDY)
# -----------------------------
def find_best_target(x, y):
    best = None
    best_dist = float("inf")

    for i in range(ROWS):
        for j in range(COLS):
            if not harvested[i][j]:
                dist = abs(x - i) + abs(y - j)  # Manhattan distance
                if dist < best_dist:
                    best_dist = dist
                    best = (i, j)

    return best


# -----------------------------
# MOVE WORKER ONE STEP
# -----------------------------
def move_towards(x, y, tx, ty):
    if x < tx:
        x += 1
    elif x > tx:
        x -= 1
    elif y < ty:
        y += 1
    elif y > ty:
        y -= 1
    return x, y


# -----------------------------
# SIMULATION
# -----------------------------
def simulate(num_workers):
    workers = []

    # start workers at random positions
    for _ in range(num_workers):
        workers.append([random.randint(0, ROWS - 1),
                        random.randint(0, COLS - 1),
                        0])  # x, y, harvested value

    total_value = 0

    for t in range(MAX_TIME):

        for w in workers:
            x, y, value = w

            # if current cell not harvested → harvest
            if not harvested[x][y]:
                gain = field[x][y] * oil_quality(t)
                w[2] += gain
                total_value += gain
                harvested[x][y] = True

            # find next target
            target = find_best_target(x, y)

            if target:
                tx, ty = target
                x, y = move_towards(x, y, tx, ty)

            w[0], w[1] = x, y

    return total_value


# -----------------------------
# RUN EXPERIMENTS
# -----------------------------
for workers in [1, 2, 3, 4, 5, 6]:
    result = simulate(workers)
    print(f"Workers: {workers} -> Total value: {result:.2f}")