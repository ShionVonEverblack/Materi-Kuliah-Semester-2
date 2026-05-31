#include <iostream>
#include <vector>
#include <omp.h>

using namespace std;

int main() {
    int N = 500; // Ukuran matriks [cite: 228]
    vector<vector<double>> A(N, vector<double>(N, 1.0));
    vector<vector<double>> B(N, vector<double>(N, 2.0));
    vector<vector<double>> C(N, vector<double>(N, 0.0));

    // --- Versi Sekuensial --- [cite: 170]
    double start_s = omp_get_wtime();
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            for (int k = 0; k < N; k++) {
                C[i][j] += A[i][k] * B[k][j];
            }
        }
    }
    double end_s = omp_get_wtime();

    cout << "Hasil Aktivitas 3.1 -Perkalian Matriks 500x500 dengan OPENMP " << endl;
    cout << "Waktu Sekuensial: " << (end_s - start_s) << " detik" << endl;

    // --- Versi Paralel --- [cite: 181]
    // Reset matriks C
    for(auto &row : C) fill(row.begin(), row.end(), 0.0);

    double start_p = omp_get_wtime();
    #pragma omp parallel for collapse(2) // Menggabungkan loop i dan j untuk efisiensi [cite: 193, 202]
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            for (int k = 0; k < N; k++) {
                C[i][j] += A[i][k] * B[k][j];
            }
        }
    }
    double end_p = omp_get_wtime();

    cout << "Waktu Paralel   : " << (end_p - start_p) << " detik" << endl;
    
    // Menampilkan 3 sampel hasil [cite: 229]
    cout << "\nSamples Hasil:" << endl;
    cout << "C[0][0]     : " << C[0][0] << endl;
    cout << "C[100][100] : " << C[100][100] << endl;
    cout << "C[250][250] : " << C[250][250] << endl;

    return 0;
}