# Venn-Diagram-Generator

# Venn Diagram Generator (Tkinter)

A simple Python GUI app that generates **2-set** or **3-set** Venn diagrams using **Tkinter**.  
Users enter comma-separated elements for each set, and the app draws the diagram and displays set operations.

## Features

- Choose between **2 sets** or **3 sets**
- Enter set elements as **comma-separated values**
- For **2 sets**, the app displays:
  - **A only** (A − B)
  - **B only** (B − A)
  - **Intersection** (A ∩ B)
  - **Union** (A ∪ B)
- Live **Power Set Size** label for each set (updates as you type)
- “Random Sets Fact Generator” button that shows a random discrete math / set theory fact

## How It Works

### Input Format
- Type elements separated by commas.
  - Example: `1,2,3,4`
  - Example: `apple,banana,orange`

### Power Set Size
- The app calculates the power set size using:
  - **|P(A)| = 2^n**, where **n** is the number of unique elements in the set.

### 2-Set Output
For sets A and B, the program computes:
- `A only = A - B`
- `B only = B - A`
- `A ∩ B`
- `A ∪ B`

### 3-Set Output
For 3 sets (A, B, C), the program currently displays:
- `A ∩ B ∩ C` (intersection of all three)

> Note: The 3-set view in the current code is focused on the triple intersection only, not all 7 regions.

## Requirements

- Python 3.x  
- Tkinter (usually included with Python)

## Run the Program

1. Save the file (example: `venn_gui.py`)
2. Run:

```bash
python venn_gui.py
