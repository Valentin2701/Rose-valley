# Rose Gathering

## Problem description

* Roses must be picked very early in the morning
* When the sun rises, the rose oil evaporates
* Workers move through rows of rose bushes picking flowers

Important factors:

* 3000-3500 kg roses = 1kg rose oil
* Roses are picked between 5:00-10:00 AM

Problem statement: 

- How can we harvest the maximum number of roses before the oil evaporates?

## Problem modelling

We assume that the field is in the form of a grid with $R$ rows and $C$ columns.
Each cell represents a rose patch (i,j)

Variables: 

* $p_{i,j}$ - number of roses
* $v_{i,j}$ - value (oil potential)

### Time-dependant oil

We assume that the oil evaporates exponentially with time

$$O(t) = O_{0} * e^{-kt}$$

Variables:

* $O(t)$ - oil quality at time t
* $O_{0}$ - initial oil quality
* $k$ - evaporation constant

So each node becomes time-dependant 
$$v_{i,j}(t) = p_{i,j} * O(t)$$

#### Multiple workers

Let the workers be $W = {w_{1}, w_{2}, ... w_{n}}$

Each worker has:

* Position ${x(t), y(t)}$
* Speed $s$
* Pick rate $r$
  
Workers either move or pick roses

$$move_time = d(v_1, v_2) / s$$
$$pick time = p_{i,j} / r$$

$$Total Yield = \sum{Workers}{\sum{Bushes picked}{v_{i,j}}}$$

We will try to maximize this total yield

## Path finding model

### Single worker model

We can use simple algorithms like: 

* Dijkstra
* A*

But since weights change, we will use time-dependent shortest path

### Multi-agent model

We want workers not to overlap too much and have maximum harvest value

This is multi-agent path optimization problem, which is similar to:

* Vehicle Routing Problem (VRP)
* Multi-agent scheduling

!!Simple heuristic!!

- Divide field into zones
- Assign each worker a zone
- Everyone uses the shortest path for his zone

## Analysing results

We present the following graphs:

* Yield vs Number of workers
* Oil quality decay over time
* Field as grid graph
* Worker efficiency comparison