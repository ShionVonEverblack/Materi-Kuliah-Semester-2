int hitung(int a, int b, int c) {
    int x = a + b;     // langkah 1
    int y = x + c;     // langkah 2: butuh hasil x  ← RAW hazard
    return y;
}