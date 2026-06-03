import random
import time

while True:
    # кожні 2 секунди виводимо випадкове число
    time.sleep(2)
    print(random.randint(0, 100))