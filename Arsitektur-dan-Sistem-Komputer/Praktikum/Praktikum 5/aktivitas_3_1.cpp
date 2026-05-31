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
    int n = 500;

    vector<vector<double>> A = buatMatriks(n);
    vector<vector<double>> B = buatMatriks(n);
    vector<vector<double>> C(n, vector<double>(n));

    double start = omp_get_wtime();

    perkalianMatriksParalel(A, B, C, n);

    double end = omp_get_wtime();
    double waktuEksekusi = end - start;

    cout << fixed << setprecision(6);

    cout << "AKTIVITAS 3.1 - PERKALIAN MATRIKS 500 x 500 DENGAN OPENMP\n";
    cout << "Jumlah thread maksimum : " << omp_get_max_threads() << endl;
    cout << "Waktu eksekusi paralel : " << waktuEksekusi << " detik\n";

    cout << "\nSampel hasil matriks C:\n";
    cout << "C[0][0]       = " << C[0][0] << endl;
    cout << "C[100][100]   = " << C[100][100] << endl;
    cout << "C[250][250]   = " << C[250][250] << endl;

    return 0;
}