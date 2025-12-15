#!/usr/bin/env python3
import threading
import random
import time
import sys


def random_calc(values: int) -> None:
    name = threading.current_thread().name

    # Pseudocode: for i = 0 to values  (=> inklusiv)
    a = [0] * (values + 1)
    b = [0] * (values + 1)
    c = [0] * (values + 1)

    for i in range(values + 1):
        a[i] = random.randint(0, 9)
        b[i] = random.randint(0, 9)
        c[i] = a[i] + b[i]

        time.sleep(0.5)
        print(f"{name}: {a[i]} + {b[i]} = {c[i]}\n", file=sys.stderr, flush=True)

    print(f"Hello my Name is: {name}\n", file=sys.stdout, flush=True)

    for i in range(values + 1):
        print(f"{name}: c[{i}] = {c[i]}\n", file=sys.stdout, flush=True)


def main() -> None:
    values = 5
    threads = [
        threading.Thread(target=random_calc, args=(values,), name=f"Thread-{t}")
        for t in range(10)
    ]

    for t in threads:
        t.start()
    for t in threads:
        t.join()

main()