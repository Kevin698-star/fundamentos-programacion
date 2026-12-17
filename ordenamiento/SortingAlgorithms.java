import java.io.*;
import java.nio.file.*;
import java.lang.management.*;
import java.util.Arrays;

public class SortingAlgorithms {

    // ── Cargar dataset ────────────────────────────────────────────────────────
    static int[] loadDataset(String filename) throws IOException {
        String content = Files.readString(Path.of(filename)).trim();
        String[] parts = content.split(",");
        int[] arr = new int[parts.length];
        for (int i = 0; i < parts.length; i++)
            arr[i] = Integer.parseInt(parts[i].trim());
        return arr;
    }

    // ── Bubble Sort ───────────────────────────────────────────────────────────
    static long[] bubbleSort(int[] input) {
        int[] a = Arrays.copyOf(input, input.length);
        long comps = 0, swaps = 0;
        int n = a.length;
        for (int i = 0; i < n - 1; i++)
            for (int j = 0; j < n - i - 1; j++) {
                comps++;
                if (a[j] > a[j+1]) { int t=a[j]; a[j]=a[j+1]; a[j+1]=t; swaps++; }
            }
        return new long[]{ comps, swaps };
    }

    // ── Insertion Sort ────────────────────────────────────────────────────────
    static long[] insertionSort(int[] input) {
        int[] a = Arrays.copyOf(input, input.length);
        long comps = 0, swaps = 0;
        for (int i = 1; i < a.length; i++) {
            int key = a[i], j = i - 1;
            while (j >= 0 && a[j] > key) { comps++; a[j+1]=a[j]; swaps++; j--; }
            comps++; a[j+1] = key;
        }
        return new long[]{ comps, swaps };
    }

    // ── QuickSort ─────────────────────────────────────────────────────────────
    static long[] compsQ = {0}, swapsQ = {0};

    static void qsHelper(int[] a, int lo, int hi) {
        if (lo < hi) {
            int pivot = a[hi], i = lo - 1;
            for (int j = lo; j < hi; j++) {
                compsQ[0]++;
                if (a[j] <= pivot) { int t=a[++i]; a[i]=a[j]; a[j]=t; swapsQ[0]++; }
            }
            int t=a[i+1]; a[i+1]=a[hi]; a[hi]=t; swapsQ[0]++;
            int p = i + 1;
            qsHelper(a, lo, p-1);
            qsHelper(a, p+1, hi);
        }
    }

    static long[] quickSort(int[] input) {
        int[] a = Arrays.copyOf(input, input.length);
        compsQ[0] = 0; swapsQ[0] = 0;
        qsHelper(a, 0, a.length - 1);
        return new long[]{ compsQ[0], swapsQ[0] };
    }

    // ── Medir y mostrar ───────────────────────────────────────────────────────
    static void run(String name, String type, int[] data) {
        Runtime rt = Runtime.getRuntime();
        rt.gc();
        long ramBefore = (rt.totalMemory() - rt.freeMemory()) / 1024;

        long cpuBefore = -1;
        try {
            com.sun.management.OperatingSystemMXBean sunOs =
                (com.sun.management.OperatingSystemMXBean)
                ManagementFactory.getOperatingSystemMXBean();
            cpuBefore = sunOs.getProcessCpuTime();
        } catch (Exception ignored) {}

        long wallStart = System.nanoTime();

        long[] stats;
        if      (type.equals("bubble"))    stats = bubbleSort(data);
        else if (type.equals("insertion")) stats = insertionSort(data);
        else                               stats = quickSort(data);

        long wallNs = System.nanoTime() - wallStart;

        long cpuMs = -1;
        try {
            com.sun.management.OperatingSystemMXBean sunOs =
                (com.sun.management.OperatingSystemMXBean)
                ManagementFactory.getOperatingSystemMXBean();
            cpuMs = (sunOs.getProcessCpuTime() - cpuBefore) / 1_000_000;
        } catch (Exception ignored) {}

        long ramAfter = (rt.totalMemory() - rt.freeMemory()) / 1024;

        System.out.println("  ------------------------------------------------");
        System.out.println("  " + name);
        System.out.println("  ------------------------------------------------");
        System.out.printf("    Comparaciones : %,d%n", stats[0]);
        System.out.printf("    Intercambios  : %,d%n", stats[1]);
        System.out.printf("    Tiempo real   : %.4f ms%n", wallNs / 1_000_000.0);
        if (cpuMs >= 0)
            System.out.printf("    Tiempo CPU    : %d ms%n", cpuMs);
        System.out.printf("    RAM antes     : %,d KB%n", ramBefore);
        System.out.printf("    RAM después   : %,d KB%n", ramAfter);
        System.out.printf("    RAM delta     : %+,d KB%n", ramAfter - ramBefore);
    }

    static void runDataset(String filename) throws IOException {
        int[] data = loadDataset(filename);
        System.out.println("\n════════════════════════════════════════════════════");
        System.out.printf( "  DATASET: %s  (%,d elementos)%n", filename, data.length);
        System.out.println("════════════════════════════════════════════════════");
        run("Bubble Sort    — O(n²)",      "bubble",    data);
        run("Insertion Sort — O(n²)",      "insertion", data);
        run("QuickSort      — O(n log n)", "quick",     data);
    }

    public static void main(String[] args) throws IOException {
        runDataset("dataset_1k.csv");
        runDataset("dataset_10k.csv");
        System.out.println();
    }
}
