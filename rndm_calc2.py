import sys
import time
import random
import threading

def worker(tid: int, values: int, sems: list[threading.Semaphore]) -> None:

    name = threading.current_thread().name
    a = [0] * (values + 1)
    b = [0] * (values + 1)
    c = [0] * (values + 1)

    for i in range(values + 1):
        a[i] = random.randint(0, 9)
        b[i] = random.randint(0, 9)
        c[i] = a[i] + b[i]

        time.sleep(0.5)
        print(f"{name}: {a[i]} + {b[i]} = {c[i]}", file=sys.stderr, flush=True)

    sems[tid].acquire()
    try:
        print(f"Hallo my Name is: {name}", flush=True)
        for i in range(values + 1):
            print(f"{name}: c[{i}] = {c[i]}", flush=True)
    finally:
        if tid + 1 < len(sems):
            sems[tid + 1].release()

def main() -> int:
    nthreads = 10
    values = 4

    if len(sys.argv) >= 2:
        nthreads = int(sys.argv[1])
    if len(sys.argv) >= 3:
        values = int(sys.argv[2])

    if nthreads <= 0:
        print("threads must be > 0", file=sys.stderr)
        return 2
    if values < 0:
        print("values must be >= 0", file=sys.stderr)
        return 2
    sems = [threading.Semaphore(0) for _ in range(nthreads)]
    sems[0].release()

    threads: list[threading.Thread] = []
    for tid in range(nthreads):
        t = threading.Thread(target=worker, args=(tid, values, sems), name=f"Thread-{tid+1}")
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    return 0

if __name__ == "__main__":
    raise SystemExit(main())