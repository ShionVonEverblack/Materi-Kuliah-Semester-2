// branch_obs.c
// Compile:
//   gcc -O0 -S branch_obs.c -o branch_O0.s
//   gcc -O2 -S branch_obs.c -o branch_O2.s

int nilai_absolut(int x) {
    if (x < 0)
        return -x;
    else
        return x;
}