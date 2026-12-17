import csv
import time
import os
import sys
import psutil

# ── Cargar dataset desde CSV ──────────────────────────────────────────────────
def load_dataset(filename):
    with open(filename, newline="") as f:
        reader = csv.reader(f)
        for row in reader:
            return [int(x.strip()) for x in row if x.strip()]

# ── Algoritmos ────────────────────────────────────────────────────────────────
def bubble_sort(arr):
    a = arr[:]
    comps = swaps = 0
    n = len(a)
    for i in range(n - 1):
        for j in range(n - i - 1):
            comps += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
    return a, comps, swaps

def insertion_sort(arr):
    a = arr[:]
    comps = swaps = 0
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            comps += 1
            a[j + 1] = a[j]
            swaps += 1
            j -= 1
        comps += 1
        a[j + 1] = key
    return a, comps, swaps

def quick_sort(arr):
    comps_ref = [0]
    swaps_ref = [0]
    def _qs(a, lo, hi):
        if lo < hi:
            pivot = a[hi]
            i = lo - 1
            for j in range(lo, hi):
                comps_ref[0] += 1
                if a[j] <= pivot:
                    i += 1
                    a[i], a[j] = a[j], a[i]
                    swaps_ref[0] += 1
            a[i + 1], a[hi] = a[hi], a[i + 1]
            swaps_ref[0] += 1
            p = i + 1
            _qs(a, lo, p - 1)
            _qs(a, p + 1, hi)
    a = arr[:]
    sys.setrecursionlimit(100000)
    _qs(a, 0, len(a) - 1)
    return a, comps_ref[0], swaps_ref[0]

# ── Medir CPU y RAM ───────────────────────────────────────────────────────────
def measure(fn, data):
    proc = psutil.Process(os.getpid())
    cpu_before  = proc.cpu_times()
    ram_before  = proc.memory_info().rss / 1024
    start       = time.perf_counter()
    _, comps, swaps = fn(data)
    elapsed     = (time.perf_counter() - start) * 1000
    cpu_after   = proc.cpu_times()
    ram_after   = proc.memory_info().rss / 1024
    cpu_ms = ((cpu_after.user - cpu_before.user) +
              (cpu_after.system - cpu_before.system)) * 1000
    return elapsed, comps, swaps, cpu_ms, ram_before, ram_after

# ── Imprimir resultados ───────────────────────────────────────────────────────
def run(name, fn, data):
    elapsed, comps, swaps, cpu_ms, ram_b, ram_a = measure(fn, data)
    print(f"  {'─'*48}")
    print(f"  {name}")
    print(f"  {'─'*48}")
    print(f"    Comparaciones : {comps:,}")
    print(f"    Intercambios  : {swaps:,}")
    print(f"    Tiempo real   : {elapsed:.4f} ms")
    print(f"    Tiempo CPU    : {cpu_ms:.4f} ms")
    print(f"    RAM antes     : {ram_b:,.1f} KB")
    print(f"    RAM después   : {ram_a:,.1f} KB")
    print(f"    RAM delta     : {ram_a - ram_b:+,.1f} KB")

def run_dataset(filename):
    data = load_dataset(filename)
    print(f"\n{'═'*52}")
    print(f"  DATASET: {filename}  ({len(data):,} elementos)")
    print(f"{'═'*52}")
    run("Bubble Sort    — O(n²)",       bubble_sort,    data)
    run("Insertion Sort — O(n²)",       insertion_sort, data)
    run("QuickSort      — O(n log n)",  quick_sort,     data)

if __name__ == "__main__":
    # pip install psutil
    run_dataset("dataset_1k.csv")
    run_dataset("dataset_10k.csv")
    print()
