

#!/usr/bin/env python3
import threading
import time

a = 5
b = 5
alock = threading.Lock()
block = threading.Lock()

def calc_add_five():
    global a, b
    with alock:
        with block:
            a += 5
            b += 5 + a
    print("calc_add_five " + " acquires lock a")
    alock.acquire()
    time.sleep(1)
    a = a + 5
    print("calc_add_five " + " acquires lock b")
    block.acquire()
    time.sleep(1)
    b = b + 5 + a
    print("calc_add_five " + " releases lock b")
    block.release()
    print("calc_add_five " + " releases lock a")
    alock.release()

def calc_add_ten():
    global a, b
    with alock:
        with block:
            b += 10
            a += 10 + b
    print("calc_add_ten " + " acquires lock b")
    block.acquire()
    time.sleep(1)
    b = b + 10
    print("calc_add_ten " + " acquires lock a")
    alock.acquire()
    time.sleep(1)
    a = a + 10 + b
    print("calc_add_ten " + " releases lock b")
    block.release()
    print("calc_add_ten " + " releases lock a")
    alock.release()

t1 = threading.Thread(target=calc_add_five)
t2 = threading.Thread(target=calc_add_ten)
t1.start()
t2.start()
t1.join()
t2.join()

print("a = " + str(a))
print("b = " + str(b))
