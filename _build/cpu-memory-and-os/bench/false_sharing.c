#define _GNU_SOURCE
#include <pthread.h>
#include <stdio.h>
#include <stdint.h>
#include <time.h>
#define ITERS 50000000L
struct packed { volatile int64_t a; volatile int64_t b; };
struct padded { volatile int64_t a; char pad[120]; volatile int64_t b; };
static struct packed P __attribute__((aligned(128)));
static struct padded Q __attribute__((aligned(128)));
static void *inc(void *p) { int64_t *x = (int64_t *)p; for (long i = 0; i < ITERS; i++) __atomic_fetch_add(x, 1, __ATOMIC_RELAXED); return 0; }
static double run(volatile int64_t *x, volatile int64_t *y) {
  struct timespec t0, t1; pthread_t a, b; cpu_set_t s;
  clock_gettime(CLOCK_MONOTONIC, &t0);
  pthread_attr_t at; pthread_attr_init(&at);
  CPU_ZERO(&s); CPU_SET(0, &s); pthread_attr_setaffinity_np(&at, sizeof s, &s); pthread_create(&a, &at, inc, (void *)x);
  CPU_ZERO(&s); CPU_SET(1, &s); pthread_attr_setaffinity_np(&at, sizeof s, &s); pthread_create(&b, &at, inc, (void *)y);
  pthread_join(a, 0); pthread_join(b, 0);
  clock_gettime(CLOCK_MONOTONIC, &t1);
  return (t1.tv_sec - t0.tv_sec) + (t1.tv_nsec - t0.tv_nsec) / 1e9;
}
int main(void) {
  for (int r = 0; r < 3; r++) {
    double s1 = run(&P.a, &P.b), s2 = run(&Q.a, &Q.b);
    printf("run %d: same line %.3f s, 128 bytes apart %.3f s, ratio %.2fx\n", r, s1, s2, s1 / s2);
  }
}
