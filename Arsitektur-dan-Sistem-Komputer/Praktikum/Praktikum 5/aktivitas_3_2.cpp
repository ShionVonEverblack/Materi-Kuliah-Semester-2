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

void perkalianMatriksSekuensial(
    const vector<vector<double>>& A,
    const vector<vector<double>>& B,
    vector<vector<double>>& C,
    int n
) {
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            C[i][j] = 0;

            for (int k = 0; k < n; k++) {
                C[i][j] += A[i][k] * B[k][j];
            }
        }
    }
}

void perkalianMatriksParalel(
    const vector<vector<double>>& A,
    const vector<vector<double>>& B,
    vector<vector<double>>& C,
    int n
) {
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
    int n = 800;

    vector<vector<double>> A = buatMatriks(n);
    vector<vector<double>> B = buatMatriks(n);
    vector<vector<double>> Cseq(n, vector<double>(n));
    vector<vector<double>> Cpar(n, vector<double>(n));

    double totalSpeedup = 0;

    cout << fixed << setprecision(6);

    cout << "AKTIVITAS 3.2 - PERBANDINGAN SEKUENSIAL VS PARALEL 800 x 800\n";
    cout << "Jumlah thread maksimum: " << omp_get_max_threads() << endl;

    cout << "\n";
    cout << left << setw(12) << "Percobaan"
         << setw(22) << "Sekuensial(detik)"
         << setw(22) << "Paralel(detik)"
         << setw(15) << "Speedup" << endl;

    for (int percobaan = 1; percobaan <= 3; percobaan++) {
        double start, end;

        start = omp_get_wtime();
        perkalianMatriksSekuensial(A, B, Cseq, n);
        end = omp_get_wtime();
        double waktuSekuensial = end - start;

        start = omp_get_wtime();
        perkalianMatriksParalel(A, B, Cpar, n);
        end = omp_get_wtime();
        double waktuParalel = end - start;

        double speedup = waktuSekuensial / waktuParalel;
        totalSpeedup += speedup;

        cout << left << setw(12) << percobaan
             << setw(22) << waktuSekuensial
             << setw(22) << waktuParalel
             << setw(15) << speedup << endl;
    }

    double rataRataSpeedup = totalSpeedup / 3.0;

    cout << "\nRata-rata speedup = " << rataRataSpeedup << endl;

    return 0;
}