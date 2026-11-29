#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#define N (1 << 24)
static unsigned char d[N];
static int cmp(const void *a, const void *b) { return *(unsigned char *)a - *(unsigned char *)b; }
static double t(void) { struct timespec s; clock_gettime(CLOCK_MONOTONIC, &s); return s.tv_sec + s.tv_nsec / 1e9; }
static long branchy(void) { long s = 0; for (int r = 0; r < 10; r++) for (int i = 0; i < N; i++) if (d[i] >= 128) s += d[i]; return s; }
static long branchless(void) { long s = 0; for (int r = 0; r < 10; r++) for (int i = 0; i < N; i++) s += d[i] & -(d[i] >> 7); return s; }
int main(void) {
  srand(42); for (int i = 0; i < N; i++) d[i] = rand() & 255;
  double a = t(); long x = branchy(); double b = t(); long y = branchless(); double c = t();
  qsort(d, N, 1, cmp);
  double e = t(); long z = branchy(); double f = t();
  printf("random branchy %.3f s, random branchless %.3f s, sorted branchy %.3f s (checksums %ld %ld %ld)\n", b - a, c - b, f - e, x, y, z);
}
