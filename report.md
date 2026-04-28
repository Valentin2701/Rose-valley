# 1. Introduction

The Bulgarian rose industry, especially in the Rose Valley, is one of the world’s leading producers of rose oil. The harvesting process is highly time-sensitive because rose petals quickly lose essential oil quality after sunrise.

This project develops a mathematical model to:

Represent rose fields as a structured system
Model time-dependent oil decay
Optimize harvesting using multiple workers
Apply graph theory and path-finding methods

The goal is to maximize total harvested rose oil using mathematical optimization.

# 2. System Representation (Graph Model)

We model the rose field as a grid graph:

Each cell represents a rose patch
Each patch contains a number of roses
Workers move between adjacent cells
Mathematical structure:
G=(V,E)
V: rose patches
E: possible movement paths
📊 Diagram 1: Field Grid Representation
[ A1 ]--[ A2 ]--[ A3 ]--[ A4 ]
  |       |       |       |
[ B1 ]--[ B2 ]--[ B3 ]--[ B4 ]
  |       |       |       |
[ C1 ]--[ C2 ]--[ C3 ]--[ C4 ]

Each node represents:

rose density
harvest value
position in field
# 3. Time-Dependent Oil Decay Model

Rose oil quality decreases over time due to evaporation after sunrise.

Exponential decay model:
O(t)=O
0
	​

e
−kt

Where:

O(t): oil quality at time t
O
0
	​

: initial quality
k: decay constant
Interpretation:
At t=0: maximum quality
As t→∞: value decreases exponentially
📊 Diagram 2: Oil Decay Curve
Oil Quality
1.0 |\
    | \
0.8 |  \
    |   \
0.6 |    \
    |     \
0.4 |      \
    |       \
0.2 |        \
    |         \
0.0 |___________\________ Time
        0   1   2   3   4
# 4. Worker Model (Multi-Agent System)

We define a set of workers:

W={w
1
	​

,w
2
	​

,...,w
n
	​

}

Each worker has:

position x(t)
speed s
harvesting rate r
Worker actions:
Move to patch
Harvest roses
Move again

Each action consumes time, reducing effective oil value.

📊 Diagram 3: Multiple Workers in Field
[ W1 → ]--[   ]--[ W2 → ]--[   ]
   |        |        |        |
[   ]--[ W3 → ]--[   ]--[   ]
   |        |        |        |
[   ]--[   ]--[ W4 → ]--[   ]
# 5. Optimization Problem

We define the total harvested value:

max
w∈W
∑
	​

(i,j)∈path(w)
∑
	​

p
i,j
	​

⋅e
−kt
Goal:

Maximize:

total roses collected
weighted by time-dependent oil quality
# 6. Path-Finding Strategy

This is a multi-agent path optimization problem, which is computationally complex. Therefore, we use a heuristic approach.

🧭 Greedy Zone Algorithm
Step 1: Divide field into zones
Zone 1 | Zone 2
----------------
Zone 3 | Zone 4
Step 2: Assign workers
Each worker is assigned to one zone
Step 3: Local optimization

Inside each zone:

always move to nearest unharvested patch
📊 Diagram 4: Zone Assignment
+---------+---------+
|   W1    |   W2    |
| Zone 1  | Zone 2  |
+---------+---------+
|   W3    |   W4    |
| Zone 3  | Zone 4  |
+---------+---------+
# 7. Simulation Model

To validate the system, we simulate:

Inputs:
number of workers
field size
decay constant k
Outputs:
total harvested oil
efficiency per worker
system performance over time
📊 Diagram 5: Yield vs Workers
Yield
 ^
 |        *
 |      *   *
 |    *       *
 |  *           *
 |*               *
 +--------------------> Workers
   1   5   10  15  20
Interpretation:
initial increase due to more labor
saturation due to congestion
optimal worker count exists
# 8. Results Discussion

The model shows:

Too few workers → under-harvesting
Optimal worker count → maximum efficiency
Too many workers → congestion and inefficiency

This creates a non-linear optimization problem with constraints.

# 9. Conclusion

This project demonstrates that rose harvesting in Bulgaria is a complex system involving:

graph theory
exponential decay
optimization
multi-agent systems

The mathematical model provides a way to optimize real agricultural processes and shows how mathematics can improve efficiency in traditional industries.