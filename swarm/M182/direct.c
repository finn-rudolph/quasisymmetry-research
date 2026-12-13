// M182 direct bounce kernel: exact evaluation of a finite Fourier series along field lines.
// b(t,u) = sum_j Re[ A_j exp(i (m_j t + k_j phi)) ],  phi = u + t/w,  k_j = P * kp_j,  A_j = ar_j + i ai_j.
// Phase factors by exact power recurrences of exp(i t) and exp(i P phi) (refreshed every 16 steps).
// Returns b, db/dt (fixed u), db/du (fixed t) at np points (t_p, u_p).
#include <math.h>
#include <stdlib.h>
#include <complex.h>

static void powers(double complex *out, int lo, int hi, double ang)
{
    // out[j - lo] = exp(i j ang), j = lo..hi, recurrence refreshed every 16 steps
    for (int j = lo; j <= hi; j++) {
        if (((j - lo) & 15) == 0) out[j - lo] = cexp(I * (double)j * ang);
        else out[j - lo] = out[j - lo - 1] * cexp(I * ang);
    }
}

void evalb(int nm, const int *m, const int *kp, const double *ar, const double *ai,
           int mmax, int kpmin, int kpmax, double P, double w,
           int np, const double *t, const double *u, double *B, double *Bt, double *Bu)
{
    #pragma omp parallel
    {
        double complex *em = malloc(sizeof(double complex) * (mmax + 1));
        double complex *ek = malloc(sizeof(double complex) * (kpmax - kpmin + 1));
        #pragma omp for schedule(static)
        for (int p = 0; p < np; p++) {
            double phi = u[p] + t[p] / w;
            powers(em, 0, mmax, t[p]);
            powers(ek, kpmin, kpmax, P * phi);
            double s0 = 0., s1 = 0., s2 = 0.;
            for (int j = 0; j < nm; j++) {
                double complex e = em[m[j]] * ek[kp[j] - kpmin];
                double re = ar[j] * creal(e) - ai[j] * cimag(e);
                double im = ar[j] * cimag(e) + ai[j] * creal(e);
                double k = P * kp[j];
                s0 += re;
                s1 -= (m[j] + k / w) * im;
                s2 -= k * im;
            }
            B[p] = s0; Bt[p] = s1; Bu[p] = s2;
        }
        free(em); free(ek);
    }
}
