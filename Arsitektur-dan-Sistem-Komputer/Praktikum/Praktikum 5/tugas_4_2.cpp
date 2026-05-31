#include <iostream>
#include <vector>
#include <iomanip>
#include <omp.h>

using namespace std;

vector<double> buatMatriks(int n) {
    vector<double> M(n * n);

    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            M[i * n + j] = (i + j) % 10 + 1;
        }
    }

    return M;
}

void perkalianSekuensial(
    const vector<double>& A,
    const vector<double>& B,
    vector<double>& C,
    int n
) {
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            double jumlah = 0;

            for (int k = 0; k < n; k++) {
                jumlah += A[i * n + k] * B[k * n + j];
            }

            C[i * n + j] = jumlah;
        }
    }
}

void perkalianParalel(
    const vector<double>& A,
    const vector<double>& B,
    vector<double>& C,
    int n,
    int jumlahThread
) {
    omp_set_num_threads(jumlahThread);

    #pragma omp parallel for collapse(2)
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            double jumlah = 0;

            for (int k = 0; k < n; k++) {
                jumlah += A[i * n + k] * B[k * n + j];
            }

            C[i * n + j] = jumlah;
        }
    }
}

int main() {
    int ukuran[] = {256, 512, 1024, 2048};
    int jumlahUkuran = 4;

    int maxThread = omp_get_max_threads();

    // Menggunakan 4 thread jika tersedia.
    // Jika perangkat hanya mendukung kurang dari 4 thread, maka memakai jumlah maksimum yang tersedia.
    int jumlahThread = 4;
    if (maxThread < 4) {
        jumlahThread = maxThread;
    }

    cout << fixed << setprecision(6);

    cout << "TUGAS PRAKTIKUM 4.2 - ANALISIS PERFORMA PERKALIAN MATRIKS\n";
    cout << "Jumlah thread maksimum perangkat : " << maxThread << endl;
    cout << "Jumlah thread paralel digunakan  : " << jumlahThread << endl;
    cout << "Rumus Speedup    = Waktu Sekuensial / Waktu Paralel\n";
    cout << "Rumus Efficiency = Speedup / Jumlah Thread\n\n";

    cout << left
         << setw(14) << "Ukuran"
         << setw(16) << "Pengukuran"
         << setw(22) << "Sekuensial(detik)"
         << setw(18) << "Paralel(detik)"
         << setw(14) << "Speedup"
         << setw(14) << "Efficiency"
         << endl;

    cout << string(98, '-') << endl;

    for (int u = 0; u < jumlahUkuran; u++) {
        int n = ukuran[u];

        vector<double> A = buatMatriks(n);
        vector<double> B = buatMatriks(n);
        vector<double> Cseq(n * n);
        vector<double> Cpar(n * n);

        double totalSekuensial = 0;
        double totalParalel = 0;
        double totalSpeedup = 0;
        double totalEfficiency = 0;

        for (int percobaan = 1; percobaan <= 3; percobaan++) {
            double start, end;

            start = omp_get_wtime();
            perkalianSekuensial(A, B, Cseq, n);
            end = omp_get_wtime();
            double waktuSekuensial = end - start;

            start = omp_get_wtime();
            perkalianParalel(A, B, Cpar, n, jumlahThread);
            end = omp_get_wtime();
            double waktuParalel = end - start;

            double speedup = waktuSekuensial / waktuParalel;
            double efficiency = speedup / jumlahThread;

            totalSekuensial += waktuSekuensial;
            totalParalel += waktuParalel;
            totalSpeedup += speedup;
            totalEfficiency += efficiency;

            string teksUkuran = to_string(n) + " x " + to_string(n);

            cout << left
                 << setw(14) << teksUkuran
                 << setw(16) << percobaan
                 << setw(22) << waktuSekuensial
                 << setw(18) << waktuParalel
                 << setw(14) << speedup
                 << setw(14) << efficiency
                 << endl;
        }

        double rataSekuensial = totalSekuensial / 3.0;
        double rataParalel = totalParalel / 3.0;
        double rataSpeedup = totalSpeedup / 3.0;
        double rataEfficiency = totalEfficiency / 3.0;

        cout << left
             << setw(14) << ""
             << setw(16) << "Rata-rata"
             << setw(22) << rataSekuensial
             << setw(18) << rataParalel
             << setw(14) << rataSpeedup
             << setw(14) << rataEfficiency
             << endl;

        cout << string(98, '-') << endl;
    }

    return 0;
}