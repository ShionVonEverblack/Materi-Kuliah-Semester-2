#include <iostream>
#include <vector>
#include <iomanip>
#include <omp.h>

using namespace std;

vector<vector<double>> buatMatriks(int n) {
    vector<vector<double>> M(n, vector<double>(n));

    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            M[i][j] = (i + j) % 10 + 1;
        }
    }

    return M;
}

void perkalianMatriksParalel(
    const vector<vector<double>>& A,
    const vector<vector<double>>& B,
    vector<vector<double>>& C,
    int n,
    int jumlahThread
) {
    omp_set_num_threads(jumlahThread);

    #pragma omp parallel for collapse(2)
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            C[i][j] = 0;

            for (int k = 0; k < n; k++) {
                C[i][j] += A[i][k] * B[k][j];
            }
        }
    }
}

int main() {
    int n = 1200;

    vector<vector<double>> A = buatMatriks(n);
    vector<vector<double>> B = buatMatriks(n);
    vector<vector<double>> C(n, vector<double>(n));

    int daftarThread[] = {1, 2, 4, 8};
    int jumlahMaksThread = omp_get_max_threads();

    double waktuSatuThread = 0;
    double waktuTercepat = 999999.0;
    int threadOptimal = 1;

    cout << fixed << setprecision(6);

    cout << "AKTIVITAS 3.3 - UJI JUMLAH THREAD PADA MATRIKS 1200 x 1200\n";
    cout << "Jumlah thread maksimum perangkat: " << jumlahMaksThread << endl;

    cout << "\n";
    cout << left << setw(18) << "Jumlah Thread"
         << setw(22) << "Waktu(detik)"
         << setw(18) << "Speedup" << endl;

    for (int i = 0; i < 4; i++) {
        int jumlahThread = daftarThread[i];

        if (jumlahThread > jumlahMaksThread) {
            cout << left << setw(18) << jumlahThread
                 << setw(22) << "Tidak didukung"
                 << setw(18) << "-" << endl;
            continue;
        }

        double start = omp_get_wtime();

        perkalianMatriksParalel(A, B, C, n, jumlahThread);

        double end = omp_get_wtime();
        double waktu = end - start;

        if (jumlahThread == 1) {
            waktuSatuThread = waktu;
        }

        double speedup = waktuSatuThread / waktu;

        if (waktu < waktuTercepat) {
            waktuTercepat = waktu;
            threadOptimal = jumlahThread;
        }

        cout << left << setw(18) << jumlahThread
             << setw(22) << waktu
             << setw(18) << speedup << endl;
    }

    cout << "\nThread paling optimal berdasarkan pengujian: "
         << threadOptimal << " thread\n";

    return 0;
}