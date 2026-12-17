#include <iostream>
#include <fstream>
#include <sstream>
#include <vector>
#include <chrono>
#include <iomanip>
#include <algorithm>
#include <string>

#ifdef _WIN32
  #include <windows.h>
  #include <psapi.h>
  #pragma comment(lib, "psapi.lib")

  long long getRamKB() {
      PROCESS_MEMORY_COUNTERS pmc;
      GetProcessMemoryInfo(GetCurrentProcess(), &pmc, sizeof(pmc));
      return pmc.WorkingSetSize / 1024;
  }
  double getCpuMs() {
      FILETIME c, e, k, u;
      GetProcessTimes(GetCurrentProcess(), &c, &e, &k, &u);
      ULARGE_INTEGER uk, uu;
      uk.LowPart=k.dwLowDateTime; uk.HighPart=k.dwHighDateTime;
      uu.LowPart=u.dwLowDateTime; uu.HighPart=u.dwHighDateTime;
      return (uk.QuadPart + uu.QuadPart) / 10000.0;
  }
#else
  #include <sys/resource.h>
  long long getRamKB() { struct rusage r; getrusage(RUSAGE_SELF,&r); return r.ru_maxrss; }
  double getCpuMs() {
      struct rusage r; getrusage(RUSAGE_SELF,&r);
      return (r.ru_utime.tv_sec+r.ru_stime.tv_sec)*1000.0
            +(r.ru_utime.tv_usec+r.ru_stime.tv_usec)/1000.0;
  }
#endif

using namespace std;
using namespace chrono;

// ── Cargar dataset ────────────────────────────────────────────────────────────
vector<int> loadDataset(const string& filename) {
    vector<int> data;
    ifstream file(filename);
    if (!file.is_open()) { cerr << "Error: no se pudo abrir " << filename << endl; exit(1); }
    string line, token;
    while (getline(file, line)) {
        istringstream ss(line);
        while (getline(ss, token, ','))
            if (!token.empty()) data.push_back(stoi(token));
    }
    return data;
}

// ── Bubble Sort ───────────────────────────────────────────────────────────────
pair<long,long> bubbleSort(vector<int> a) {
    long comps=0, swaps=0;
    int n=a.size();
    for (int i=0;i<n-1;i++)
        for (int j=0;j<n-i-1;j++) {
            comps++;
            if (a[j]>a[j+1]) { swap(a[j],a[j+1]); swaps++; }
        }
    return {comps,swaps};
}

// ── Insertion Sort ────────────────────────────────────────────────────────────
pair<long,long> insertionSort(vector<int> a) {
    long comps=0, swaps=0;
    int n=a.size();
    for (int i=1;i<n;i++) {
        int key=a[i], j=i-1;
        while (j>=0 && a[j]>key) { comps++; a[j+1]=a[j]; swaps++; j--; }
        comps++; a[j+1]=key;
    }
    return {comps,swaps};
}

// ── QuickSort ─────────────────────────────────────────────────────────────────
long gComps=0, gSwaps=0;
void qsHelper(vector<int>& a, int lo, int hi) {
    if (lo<hi) {
        int pivot=a[hi], i=lo-1;
        for (int j=lo;j<hi;j++) {
            gComps++;
            if (a[j]<=pivot) { swap(a[++i],a[j]); gSwaps++; }
        }
        swap(a[i+1],a[hi]); gSwaps++;
        int p=i+1;
        qsHelper(a,lo,p-1);
        qsHelper(a,p+1,hi);
    }
}
pair<long,long> quickSort(vector<int> a) {
    gComps=0; gSwaps=0;
    qsHelper(a,0,(int)a.size()-1);
    return {gComps,gSwaps};
}

// ── Medir y mostrar ───────────────────────────────────────────────────────────
void run(const string& name, int algo, const vector<int>& data) {
    long long ramBefore = getRamKB();
    double    cpuBefore = getCpuMs();
    auto      wallStart = high_resolution_clock::now();

    pair<long,long> stats;
    if      (algo==0) stats = bubbleSort(data);
    else if (algo==1) stats = insertionSort(data);
    else              stats = quickSort(data);

    double   wallMs  = duration<double,milli>(high_resolution_clock::now()-wallStart).count();
    double   cpuMs   = getCpuMs() - cpuBefore;
    long long ramAfter = getRamKB();

    cout << "  ------------------------------------------------\n";
    cout << "  " << name << "\n";
    cout << "  ------------------------------------------------\n";
    cout << fixed << setprecision(4);
    cout << "    Comparaciones : " << stats.first  << "\n";
    cout << "    Intercambios  : " << stats.second << "\n";
    cout << "    Tiempo real   : " << wallMs   << " ms\n";
    cout << "    Tiempo CPU    : " << cpuMs    << " ms\n";
    cout << "    RAM antes     : " << ramBefore << " KB\n";
    cout << "    RAM después   : " << ramAfter  << " KB\n";
    cout << "    RAM delta     : " << (ramAfter-ramBefore) << " KB\n";
}

void runDataset(const string& filename, const vector<int>& data) {
    cout << "\n════════════════════════════════════════════════════\n";
    cout << "  DATASET: " << filename << "  (" << data.size() << " elementos)\n";
    cout << "════════════════════════════════════════════════════\n";
    run("Bubble Sort    — O(n²)",      0, data);
    run("Insertion Sort — O(n²)",      1, data);
    run("QuickSort      — O(n log n)", 2, data);
}

int main() {
    auto data1k  = loadDataset("dataset_1k.csv");
    auto data10k = loadDataset("dataset_10k.csv");

    runDataset("dataset_1k.csv",  data1k);
    runDataset("dataset_10k.csv", data10k);

    cout << endl;
    return 0;
}
