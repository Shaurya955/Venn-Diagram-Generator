from tkinter import *
import random

root = Tk()
root.title("Venn Diagram Generator")
root.geometry("1000x800")

# Discrete Knowledge Facts
discrete_knowledge = [
    "A Venn diagram is a visual representation of mathematical or logical relationships between sets.",
    "The union of two sets includes all elements from both sets without duplication.",
    "The intersection of two sets contains only the elements that are common to both sets.",
    "A set is a collection of distinct objects, considered as an object in its own right.",
    "The complement of a set contains all elements not in the set, relative to the universal set.",
    "Two sets are disjoint if their intersection is empty.",
    "The universal set is the set of all possible elements under consideration.",
    "Set difference A - B consists of elements in A but not in B.",
    "Venn diagrams can represent more than three sets, though it becomes harder to draw them accurately.",
    "Inclusion-exclusion principle helps calculate the size of unions of overlapping sets.",
    "Subsets are sets whose elements all belong to another set.",
    "If A ⊆ B, then A is a subset of B.",
    "The Cartesian product of two sets A and B is the set of all ordered pairs (a, b) where a ∈ A and b ∈ B.",
    "A power set is the set of all subsets of a set, including the empty set and the set itself.",
    "Two sets are equal if and only if they have exactly the same elements.",
    "A proper subset of a set A is a subset that is not equal to A.",
    "The symmetric difference of sets A and B contains elements in either A or B, but not both.",
    "The empty set, denoted ∅, is the set with no elements.",
    "De Morgan’s laws relate the complement of unions and intersections of sets.",
    "A partition of a set is a division of the set into non-overlapping and non-empty subsets.",
    "Set theory is the foundation of most branches of mathematics.",
    "Logic diagrams, such as Venn diagrams, are used to illustrate syllogisms in formal logic.",
    "Boolean algebra and set theory share many concepts, like unions and intersections.",
    "If A ∩ B = A, then A is a subset of B.",
    "The cardinality of a set is the number of elements in the set.",
    "Ordered pairs differ from sets as the order of elements matters in pairs.",
    "In database theory, Venn diagrams can represent joins between tables.",
    "In a three-set Venn diagram, there are 8 possible regions, including intersections.",
    "Multisets allow duplicate elements, unlike sets.",
    "The complement of the universal set is the empty set.",
    "A singleton set is a set containing exactly one element.",
    "In a universal set U, the complement of a set A is denoted A' and is defined as U - A.",
    "A proper superset of a set A contains all elements of A and at least one additional element.",
    "The cardinality of the Cartesian product A × B is the product of the cardinalities of A and B.",
    "In set-builder notation, {x | P(x)} defines a set of elements x for which P(x) is true."
]

# Frames
top_frame = Frame(root)
top_frame.pack(side=TOP, fill=X, pady=10)

input_frame = Frame(root)
input_frame.pack(pady=5)

canvas_frame = Frame(root)
canvas_frame.pack(pady=20)

canvas = Canvas(canvas_frame, width=600, height=500, bg="white")
canvas.pack()

fact_label = Label(top_frame, text="", wraplength=300, justify="left")
fact_label.grid(row=1, column=0, padx=100)

# Utility funcs
def power_set_size(set_input):
    user_set = set(set_input.split(","))
    return 2 ** len(user_set)

def update_powerset_size(set_input, label):
    label.config(text=f"Power Set Size: {power_set_size(set_input)}")

def display_fact():
    fact_label.config(text=random.choice(discrete_knowledge))

def clear_input_frame():
    for widget in input_frame.winfo_children():
        widget.destroy()

# Drawing
def create_venn(*sets):
    canvas.delete("all")

    if len(sets) == 2:
        canvas.create_oval(150, 30, 350, 200, outline="blue", width=2)
        canvas.create_oval(250, 30, 450, 200, outline="red", width=2)

        set1 = set(sets[0].split(","))
        set2 = set(sets[1].split(","))

        only_set1 = sorted(set1 - set2)
        only_set2 = sorted(set2 - set1)
        intersection = sorted(set1 & set2)
        union = sorted(set1 | set2)

        canvas.create_text(200, 115, text=", ".join(only_set1), fill="blue")
        canvas.create_text(400, 115, text=", ".join(only_set2), fill="red")
        canvas.create_text(300, 115, text=", ".join(intersection), fill="purple")

        canvas.create_text(300, 225, text="A ∪ B: " + ", ".join(union))
        canvas.create_text(300, 245, text="A ∩ B: " + ", ".join(intersection))
        canvas.create_text(300, 265, text="A only: " + ", ".join(only_set1))
        canvas.create_text(300, 285, text="B only: " + ", ".join(only_set2))

    elif len(sets) == 3:
        canvas.create_oval(120, 100, 320, 300, outline="blue", width=2)
        canvas.create_oval(220, 100, 420, 300, outline="red", width=2)
        canvas.create_oval(170, 10, 370, 200, outline="green", width=2)

        set1 = set(sets[0].split(","))
        set2 = set(sets[1].split(","))
        set3 = set(sets[2].split(","))

        intersection_123 = sorted(set1 & set2 & set3)

        canvas.create_text(270, 165, text=", ".join(intersection_123))

def decide():
    clear_input_frame()
    decider = set_count_entry.get().strip()

    if decider not in {"2", "3"}:
        Label(input_frame, text="Please enter '2' or '3'.", fg="red").pack()
        return

    entries = []

    for i in range(int(decider)):
        Label(input_frame, text=f"Enter elements of Set {chr(65+i)}:").pack()
        entry = Entry(input_frame, width=40)
        entry.pack()
        label = Label(input_frame, text="Power Set Size:")
        label.pack()
        entry.bind("<KeyRelease>", lambda e, ent=entry, lbl=label: update_powerset_size(ent.get(), lbl))
        entries.append(entry)

    Button(
        input_frame,
        text="Generate Venn Diagram",
        command=lambda: create_venn(*(e.get() for e in entries))
    ).pack(pady=10)

Label(top_frame, text="How many sets? (2 or 3):").grid(row=0, column=7, padx=10)
set_count_entry = Entry(top_frame, width=10)
set_count_entry.grid(row=0, column=8)

Button(top_frame, text="Submit", command=decide).grid(row=1, column=8, pady=10)
Button(top_frame, text="Random Sets Fact Generator", command=display_fact).grid(row=0, column=0, padx=100)

root.mainloop()