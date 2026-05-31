#include <stdio.h> 
#include <time.h> 

void compute(int* a, int* b, int n) { 
	for (int i = 0; i < n; i++) { 
		a[i] = a[i] + b[i]; // instruksi berurutan 
		a[i] = a[i] * 2; 
	} 
} 

int main() 
{ 
	int n = 10000000; 
	int a[100] = {}, b[100] = {}; 
	clock_t t = clock(); 

	for(int i=0;i<1000;i++) compute(a,b,100); 
	printf("Waktu: %.3f ms\n", (double)(clock()-t)/CLOCKS_PER_SEC*1000); 

}
