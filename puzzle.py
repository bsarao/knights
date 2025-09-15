from logic import *

AKnight = Symbol("A is a Knight")
AKnave = Symbol("A is a Knave")

BKnight = Symbol("B is a Knight")
BKnave = Symbol("B is a Knave")

CKnight = Symbol("C is a Knight")
CKnave = Symbol("C is a Knave")

# Puzzle 0
# A says "I am both a knight and a knave."
knowledge0 = And(
    Or(AKnight, AKnave),  # A is either a knight or a knave
    Not(And(AKnight, AKnave)),  # A cannot be both

    Implication(AKnight, And(AKnight, AKnave)),  # If A is a knight, then his statement is true
    Implication(AKnave, Not(And(AKnight, AKnave)))  # If A is a knave, then his statement is false
)

# Puzzle 1
# A says "We are both knaves."
# B says nothing.
knowledge1 = And(
    Or(AKnight, AKnave),  # A is either a knight or a knave
    Not(And(AKnight, AKnave)),  # A cannot be both
    Or(BKnight, BKnave),  # B is either a knight or a knave
    Not(And(BKnight, BKnave)),  # B cannot be both

    Implication(AKnight, And(AKnave, BKnave)),  # If A is a knight, then his statement is true
    Implication(AKnave, Not(And(AKnave, BKnave)))  # If A is a knave, then his statement is false

)

# Puzzle 2
# A says "We are the same kind."
# B says "We are of different kinds."
knowledge2 = And(
    Or(AKnight, AKnave),  # A is either a knight or a knave
    Not(And(AKnight, AKnave)),  # A cannot be both
    Or(BKnight, BKnave),  # B is either a knight or a knave
    Not(And(BKnight, BKnave)),  # B cannot be both

    Implication(AKnight, Or(And(AKnight, BKnight), And(AKnave, BKnave))),  # If A is a knight, then his statement is true
    Implication(AKnave, Not(Or(And(AKnight, BKnight), And(AKnave, BKnave)))),  # If A is a knave, then his statement is false1

    Implication(BKnight, Or(And(AKnight, BKnave), And(AKnave, BKnight))),  # If B is a knight, then his statement is true
    Implication(BKnave, Not(Or(And(AKnight, BKnave), And(AKnave, BKnight))))  # If B is a knave, then his statement is false
)

# Puzzle 3
# A says either "I am a knight." or "I am a knave.", but you don't know which.
# B says "A said 'I am a knave'."
# B says "C is a knave."
# C says "A is a knight."

knowledge3 = And(
    Or(AKnight, AKnave),  # A is either a knight or a knave
    Not(And(AKnight, AKnave)),  # A cannot be both
    Or(BKnight, BKnave),  # B is either a knight or a knave
    Not(And(BKnight, BKnave)),  # B cannot be both
    Or(CKnight, CKnave),  # C is either a knight or a knave
    Not(And(CKnight, CKnave)),  # C cannot be both

    Implication(AKnight, Or(AKnight, AKnave)),  # If A is a knight, then his statement is true
    Implication(AKnave, Not(Or(AKnight, AKnave))),  # If A is a knave, then his statement is false

    Implication(BKnight, AKnave),  # If B is a knight, then his statement is true
    Implication(BKnave, Not(AKnave)),  # If B is a knave, then his statement is false

    Implication(BKnight, CKnave),  # If B is a knight, then his statement is true
    Implication(BKnave, Not(CKnave)),  # If B is a knave, then his statement is false

    Implication(CKnight, AKnight),  # If C is a knight, then his statement is true
    Implication(CKnave, Not(AKnight))  # If C is a knave, then his statement is false

)

# Puzzle 4
# A says "B is a knave."
# B says "C says 'A is a knave'."
# C says "B is a knight."

knowledge4 = And(
    Or(AKnight, AKnave),  # A is either a knight or a knave
    Not(And(AKnight, AKnave)),  # A cannot be both
    Or(BKnight, BKnave),  # B is either a knight or a knave
    Not(And(BKnight, BKnave)),  # B cannot be both
    Or(CKnight, CKnave),  # C is either a knight or a knave
    Not(And(CKnight, CKnave)),  # C cannot be both

    Implication(AKnight, BKnave),  # If A is a knight, then his statement is true
    Implication(AKnave, Not(BKnave)),  # If A is a knave, then his statement is false

    Implication(BKnight, AKnave),  # If B is a knight, then his statement is true
    Implication(BKnave, Not(AKnave)),  # If B is a knave, then his statement is false

    Implication(CKnight, BKnight),  # If C is a knight, then his statement is true
    Implication(CKnave, Not(BKnight)),  # If C is a knave, then his statement is false

    Implication(BKnight, And(
        Implication(CKnight, AKnave),
        Implication(CKnave, Not(AKnave))
    )),
    Implication(BKnave, And(
        Implication(CKnight, Not(AKnave)),
        Implication(CKnave, AKnave)
    ))
)

def main():
    symbols = [AKnight, AKnave, BKnight, BKnave, CKnight, CKnave]
    puzzles = [
        ("Puzzle 0", knowledge0),
        ("Puzzle 1", knowledge1),
        ("Puzzle 2", knowledge2),
        ("Puzzle 3", knowledge3),
        ("Puzzle 4", knowledge4) 
    ]
    for puzzle, knowledge in puzzles:
        print(puzzle)
        if len(knowledge.conjuncts) == 0:
            print("    Not yet implemented.")
        else:
            for symbol in symbols:
                if model_check(knowledge, symbol):
                    print(f"    {symbol}")


if __name__ == "__main__":
    main()
