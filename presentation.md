# Introduction

The Bulgarian rose industry is globally unique. The region known as the Rose Valley is one of the most important producers of rose oil in the world, responsible for a large share of the global production of Rosa damascena oil.

What makes it special is not only its cultural importance, but also its extreme time sensitivity — roses must be harvested in a very short morning window, before the sun reduces their oil quality.

This inspired my project:

How can mathematics help us optimize the harvesting process?

# Global context

Rose oil is not just a local product — it is a global luxury material.

Bulgaria produces around 30–40% of the world’s rose oil
It is used in:
* high-end perfumes (like Chanel and Dior)
* cosmetics
* aromatherapy products

Other major producers include:

* Turkey 🇹🇷
* Iran 🇮🇷
* Morocco 🇲🇦

However, Bulgarian rose oil is considered one of the highest quality due to the unique climate of the Valley — a combination of mountains, temperature differences, and humidity.

This makes the Rose Valley a natural optimization system in itself, which is why it is perfect for mathematical modeling.

# Mathematical idea of the project

The main idea of the project is to transform the rose fields into a mathematical system.

I model the field as a graph, where:

* Each node represents a rose patch
* Each connection represents movement between patches
* Each worker moves through this graph collecting roses

This allows us to use graph theory and optimization techniques.

# The most important real-world effect: Time

One of the key facts is that rose oil quality decreases over time.

This is modeled using exponential decay:

$$O(t) = O_{0} * e^{-kt}$$

This means:

* The earlier a rose is picked, the more valuable it is
* Delay leads to exponential loss of quality

So harvesting is not just about speed — it is about timing optimization.

# Multiple workers problem

The second part of the model introduces multiple workers.

This creates a complex system where:

* workers move simultaneously
* they cannot overlap efficiently
* coordination becomes important

The goal becomes:

How do we distribute workers to maximize total harvested value before time reduces quality?

This turns the problem into a multi-agent optimization problem, similar to real-world logistics systems.

# Path optimization idea

Instead of random movement, I used a zone-based strategy:

* The field is divided into regions
* Each worker is assigned a zone
* Inside each zone, workers use a greedy shortest-path strategy

This reduces overlap and improves efficiency.

# Results and interpretations

The model shows a very important result:

* Adding workers increases harvest at first
* But after a certain point, efficiency decreases due to congestion

This means there is an optimal number of workers, which is a classic optimization result seen in many real systems.

# Why this matters

Although this is a mathematical model, it reflects real agricultural decision-making.

Similar optimization problems appear in:

* logistics and delivery systems
* factory production planning
* robotics (multi-agent coordination)

So the same mathematics used here can be applied far beyond agriculture.

# Conclusion

This project demonstrates how a traditional Bulgarian industry can be modeled using modern mathematics.

By combining:

* graph theory
* exponential decay
* optimization
* multi-agent systems

we can better understand and improve a real-world process that is both culturally and economically significant.

# Final line

What I found most interesting is that something as traditional as rose harvesting in Bulgaria can be described using the same mathematical principles that are used in computer science, robotics, and artificial intelligence.