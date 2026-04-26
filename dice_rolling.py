# Dice Rolling Program (Roll 6 Times)

import random

print("Dice Rolling Program (6 Times)\n")

for i in range(1, 7):
    roll = random.randint(1, 6)
    print(f"Roll {i}: {roll}")

print("\nAll 6 rolls completed!")
