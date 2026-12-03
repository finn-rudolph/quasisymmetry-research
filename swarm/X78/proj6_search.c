// Ordinary Taylor coefficients evaluate shared monomial circuits from the raw rows.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef int Jet[10];
typedef int Pair[2];
typedef struct {Jet *data,*values; Pair *products,**sums; int *sizes,ng,nr;} Graph;
static int inv[P],ni,ii,hf;
static Jet *x;
static Graph flow,xi,w,h,w6,h6;
static int extra;

static int mod(int a) {a %= P; return a<0 ? P+a : a;}
static int mul(const Jet a, const Jet b, int n) {
    int sum=0;
    for (int j=0; j<=n; ++j) sum+=a[j]*b[n-j];
    return sum % P;
}
static int readint(FILE*f) {int a; if(fscanf(f,"%d",&a)!=1) abort(); return a;}
static Graph graph(FILE*f) {
    Graph g={0};
    g.ng=readint(f);g.nr=readint(f);
    g.data=calloc(ni+g.ng+1,sizeof(Jet));g.values=calloc(g.nr,sizeof(Jet));
    g.products=calloc(g.ng,sizeof(Pair));g.sums=calloc(g.nr,sizeof(Pair*));g.sizes=calloc(g.nr,sizeof(int));
    for(int j=0;j<g.ng;++j) for(int k=0;k<2;++k) g.products[j][k]=readint(f);
    for(int j=0;j<g.nr;++j) {
        int sz=g.sizes[j]=readint(f);g.sums[j]=calloc(sz,sizeof(Pair));
        for(int k=0;k<sz;++k) for(int l=0;l<2;++l) g.sums[j][k][l]=readint(f);
    }
    return g;
}
static void eval(Graph* g,int n) {
    int i=0;
    for(;i<ni;++i) g->data[i][n]=x[i][n];
    g->data[i++][n]=(n==0);
    for(int j=0;j<g->ng;++j) {
        int *e=g->products[j];
        g->data[i++][n]=mul(g->data[e[0]],g->data[e[1]],n);
    }
    for(int r=0;r<g->nr;++r) {
        int sum=0;
        for(int j=0;j<g->sizes[r];++j) {
            int *term=g->sums[r][j];
            sum+=term[1]*g->data[term[0]][n];
        }
        g->values[r][n]=sum%P;
    }
}
static void inverses(int n) {
    int vars[]={0,1,4,5};
    for(int j=0;j<4;++j) {
        int *y=x[vars[j]],*z=x[9+j];
        if(n==0) z[0]=inv[y[0]];
        else {
            int c=0;
            for(int k=1;k<=n;++k) c+=y[k]*z[n-k];
            z[n]=mod(-z[0]*c);
        }
    }
}
static void advance(int n) {
    inverses(n);eval(&flow,n);
    int f[]={x[2][n]-2*mul(x[1],x[4],n),x[3][n]-2*mul(x[0],x[5],n),
        hf*x[0][n]-2*mul(x[3],x[4],n),hf*x[1][n]-2*mul(x[2],x[5],n),
        x[6][n],x[7][n],flow.values[0][n],flow.values[1][n],
        (mul(flow.values[0],x[7],n)-mul(flow.values[1],x[6],n))*(-ii)*inv[2]+flow.values[2][n]};
    for(int j=0;j<9;++j) x[j][n+1]=mod(f[j]*inv[n+1]);
}
static void jets(int maxj,int n) {
    x[13][n]=(n==0 ? xi.values[0][0] : 0);
    int f=1;
    for(int j=1;j<=maxj;++j) {
        f=f*(n+j)%P;
        if(j>=2) for(int k=0;k<2;++k) x[14+2*(j-2)+k][n]=f*x[4+k][j+n]%P;
    }
}
static void solve(int n,int mat[5][6],int *answer) {
    for(int j=0;j<n;++j) {
        int k=j;
        while(k<n && !mat[k][j]) ++k;
        if(k==n) {fprintf(stderr,"guarded recovery singular\n");abort();}
        for(int a=j;a<=n;++a) {int q=mat[j][a];mat[j][a]=mat[k][a];mat[k][a]=q;}
        int z=inv[mat[j][j]];
        for(int a=j;a<=n;++a) mat[j][a]=mat[j][a]*z%P;
        for(int b=0;b<n;++b) if(b!=j) {
            int t=mat[b][j];
            for(int a=j;a<=n;++a) mat[b][a]=mod(mat[b][a]-t*mat[j][a]);
        }
    }
    for(int i=0;i<n;++i) answer[i]=mat[i][n];
}
static void recover(Graph*g,int n,int sel[][2],int* answer) {
    int mat[5][6];
    for(int i=0;i<n;++i) {
        int d=sel[i][1],offset=(n+1)*sel[i][0];
        for(int j=0;j<n;++j) mat[i][j]=g->values[offset+1+j][d];
        mat[i][n]=mod(-g->values[offset][d]);
    }
    solve(n,mat,answer);
}
static int residual(Graph*g,int offset,int n,int size,const int* values) {
    int z=g->values[offset][n];
    for(int j=0;j<size;++j) z+=g->values[offset+1+j][n]*values[j];
    return mod(z);
}
static int test(const int* pt,int* profile) {
    int t=pt[0],c=pt[1],d=pt[2],a=pt[3],u=pt[4],v=pt[5],j=pt[6],k=inv[t],b=mod(a+t);
    if(!mod(hf-a*a-2*t*c) || !mod(hf-b*b+2*t*d)) return 0;
    int st[]={1,k,a,mod(a*k+1),t*c%P,d*k%P,t*c*u%P,d*k*v%P,j};
    for(int i=0;i<9;++i) x[i][0]=st[i];
    advance(0);inverses(1);eval(&xi,0);eval(&xi,1);
    if(xi.values[0][1]) return 1;
    for(int n=1;n<8;++n) advance(n);
    for(int n=0;n<=2;++n) {jets(6,n);eval(&w,n);}
    int m[4],sel5[][2]={{0,0},{1,0},{0,1},{1,1}};recover(&w,4,sel5,m);
    for(int i=0;i<2;++i) {
        int z=w.values[i*5][2];
        for(int j=0;j<4;++j) z+=w.values[i*5+1+j][2]*m[j];
        if(z%P) return 2;
    }
    for(int n=0;n<=1;++n) eval(&h,n);
    if(!h.values[1][0]) abort();
    int z=h.values[0][0];
    for(int j=0;j<4;++j) z+=h.values[2+j][0]*m[j];
    int h4=mod(-z*inv[h.values[1][0]]);
    z=h.values[0][1]+h4*h.values[1][1];
    for(int j=0;j<4;++j) z+=h.values[2+j][1]*m[j];
    if(z%P) return 3;
    profile[0]=xi.values[0][0];profile[5]=h4;
    for(int j=0;j<4;++j) profile[j+1]=m[j];
    if(!extra) return 4;
    advance(8);
    for(int n=0;n<=2;++n) {
        jets(7,n);
        for(int j=0;j<4;++j) x[30+j][n]=n==0 ? m[j] : 0;
        x[34][n]=n==0 ? h4 : 0;
        eval(&w6,n);
    }
    int sel6[][2]={{0,0},{1,0},{2,0},{0,1},{2,1}},quartic[5];
    recover(&w6,5,sel6,quartic);
    if(residual(&w6,6,1,5,quartic)) return 4;
    if(extra==1 || residual(&w6,0,2,5,quartic)) return 5;
    if(extra==2 || residual(&w6,12,2,5,quartic)) return 6;
    if(extra==3) return 7;
    for(int n=0;n<=1;++n) eval(&h6,n);
    int rest[6]={0};
    for(int j=0;j<5;++j) rest[1+j]=quartic[j];
    if(!h6.values[1][0]) abort();
    rest[0]=mod(-residual(&h6,0,0,6,rest)*inv[h6.values[1][0]]);
    return residual(&h6,0,1,6,rest) ? 7 : 8;
}
static uint32_t seed;
static uint32_t random32(void) {
    seed^=seed<<13;seed^=seed>>17;seed^=seed<<5;return seed;
}
int main(int argc,char** argv) {
    if(argc!=6) return 2;
    FILE* model=fopen(argv[1],"r");
    if(!model) return 2;
    ni=readint(model);ii=readint(model);hf=readint(model);x=calloc(ni,sizeof(Jet));
    flow=graph(model);xi=graph(model);w=graph(model);h=graph(model);extra=atoi(argv[5]);
    if(extra) {w6=graph(model);h6=graph(model);}
    fclose(model);
    for(int j=1;j<P;++j) for(int k=1;k<P;++k) if((j*k)%P==1) inv[j]=k;
    int maxn=atoi(argv[2]),limit=atoi(argv[3]);seed=atoi(argv[4]);
    int reached[9]={0};
    printf("p %d i %d delta 1 seed %u\n",P,ii,seed);fflush(stdout);
    for(int trial=0;trial<maxn && reached[4+extra]<limit;++trial) {
        int pt[7],upper[6];
        for(int i=0;i<7;++i) pt[i]=i<3 ? 1+random32()%(P-1) : random32()%P;
        int r=test(pt,upper);
        for(int i=0;i<=r;++i) ++reached[i];
        if(r==4+extra) {
            printf("point");
            for(int i=0;i<7;++i) printf(" %d",pt[i]);
            for(int i=0;i<6;++i) printf(" %d",upper[i]);
            printf("\n");fflush(stdout);
        }
    }
    printf("stage counts");for(int i=0;i<=4+extra;++i) printf(" %d",reached[i]);
    printf("\n");return 0;
}
