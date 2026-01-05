#!/usr/bin/python3

import numpy as np
import matplotlib.pyplot as plt
from collections import Counter

def get_left_digit(n):
    return int(str(n)[0])

def get_right_digit(n):
    return int(str(n)[-1])

logs = np.random.uniform(-10, 10, size = (100000,))
numbers = [int(np.exp(log)) for log in logs]
left_digits  = [get_left_digit(n) for n in numbers]
right_digits = [get_right_digit(n) for n in numbers]

fig, axes = plt.subplots(ncols = 2, figsize = (10, 6))

ax1, ax2 = axes

counter_left = Counter(left_digits)
numbers, counts = zip(*sorted(counter_left.items()))
ax1.bar(numbers, counts, alpha = 0.5)
ax1.set_title('bedford left digits', fontsize = 10)
ax1.set_xticks(list(range(10)))

counter_right = Counter(right_digits)
numbers, counts = zip(*sorted(counter_right.items()))
ax2.bar(numbers, counts, alpha = 0.5)
ax2.set_title('bedford right digits', fontsize = 10)
ax2.set_xticks(list(range(10)))

plt.suptitle("What the fuck is going on here?")
plt.show()
