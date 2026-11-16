#define _GNU_SOURCE
/* Exact input chunks -> anonymous seekable input -> msolve.
 * No Python, network, scheduler, git, or file larger than 1.4 MB.
 * Only the solver's anonymous output descriptors may exceed that size.
 */
#include <errno.h>
#include <fcntl.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/resource.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <time.h>
#include <unistd.h>

static volatile sig_atomic_t requested_signal=0;
static volatile sig_atomic_t solver_pid=-1;
static void stop_solver(int sig) {
    requested_signal=sig;
    if (solver_pid>0) kill((pid_t)solver_pid,SIGTERM);
}
static void fail(const char *what) { perror(what); exit(2); }
static void write_all(int fd,const void *buf,size_t n) {
    const char *p=buf;
    while(n) {
        ssize_t got=write(fd,p,n);
        if(got<0) { if(errno==EINTR) continue; fail("write"); }
        if(!got) { errno=EIO;fail("short write"); }
        p+=got;n-=(size_t)got;
    }
}
static long long join_input(int output,int argc,char **argv,int first) {
    char buffer[65536];long long total=0;
    for(int i=first;i<argc;i++) {
        int fd=open(argv[i],O_RDONLY);if(fd<0) fail("open input chunk");
        for(;;) {
            ssize_t n=read(fd,buffer,sizeof(buffer));
            if(n<0) { if(errno==EINTR) continue;fail("read input chunk"); }
            if(!n) break;
            write_all(output,buffer,(size_t)n);total+=n;
        }
        close(fd);
    }
    if(lseek(output,0,SEEK_SET)<0) fail("rewind input");
    return total;
}
static int dump_chunks(int fd,const char *prefix,const char *kind) {
    enum {CHUNK=1400000};
    char *buffer=malloc(CHUNK);if(!buffer) fail("malloc chunk");
    if(lseek(fd,0,SEEK_SET)<0) fail("rewind output");
    int count=0;
    for(;;) {
        size_t filled=0;
        while(filled<CHUNK) {
            ssize_t n=read(fd,buffer+filled,CHUNK-filled);
            if(n<0) { if(errno==EINTR) continue;fail("read solver output"); }
            if(!n) break;
            filled+=(size_t)n;
        }
        if(!filled) break;
        char path[4096];
        if(snprintf(path,sizeof(path),"%s.%s.part%04d.txt",prefix,kind,count)>=(int)sizeof(path)) {
            errno=ENAMETOOLONG;fail("output prefix");
        }
        int out=open(path,O_WRONLY|O_CREAT|O_TRUNC,0666);if(out<0) fail("create output chunk");
        write_all(out,buffer,filled);close(out);count++;
    }
    free(buffer);return count;
}
int main(int argc,char **argv) {
    if(argc<4) { fprintf(stderr,"usage: msolve_memfd OUTPUT_PREFIX THREADS INPUT_PART...\n");return 2; }
    if(strncmp(argv[1],"swarm/X29/cluster/results/",26) || strstr(argv[1],"..")) {
        fprintf(stderr,"output prefix must be inside swarm/X29/cluster/results/\n");return 2;
    }
    int threads=atoi(argv[2]);if(threads<1||threads>4) { fprintf(stderr,"threads must be 1..4\n");return 2; }
    int input=memfd_create("X29_msolve_input",0);
    int answer=memfd_create("X29_msolve_answer",0);
    int logfd=memfd_create("X29_msolve_log",0);
    if(input<0||answer<0||logfd<0) fail("memfd_create");
    long long bytes=join_input(input,argc,argv,3);
    struct timespec start,end;if(clock_gettime(CLOCK_MONOTONIC,&start)) fail("clock_gettime");
    struct sigaction sa;memset(&sa,0,sizeof(sa));sa.sa_handler=stop_solver;
    sigemptyset(&sa.sa_mask);sigaction(SIGTERM,&sa,NULL);sigaction(SIGINT,&sa,NULL);
    pid_t child=fork();if(child<0) fail("fork");
    if(!child) {
        signal(SIGTERM,SIG_DFL);signal(SIGINT,SIG_DFL);
        struct rlimit fsize={64UL*1024*1024,64UL*1024*1024};
        struct rlimit core={0,0};setrlimit(RLIMIT_FSIZE,&fsize);setrlimit(RLIMIT_CORE,&core);
        if(dup2(logfd,STDOUT_FILENO)<0||dup2(logfd,STDERR_FILENO)<0) fail("dup2");
        char inpath[64],outpath[64];snprintf(inpath,sizeof(inpath),"/proc/self/fd/%d",input);
        snprintf(outpath,sizeof(outpath),"/proc/self/fd/%d",answer);
        char *command[]={"msolve","-f",inpath,"-o",outpath,"-t",argv[2],"-v","2","-g","1",NULL};
        execvp(command[0],command);fail("exec msolve");
    }
    solver_pid=child;
    if(requested_signal) kill(child,SIGTERM);
    int status=0;
    while(waitpid(child,&status,0)<0) { if(errno!=EINTR) fail("waitpid"); }
    solver_pid=-1;
    clock_gettime(CLOCK_MONOTONIC,&end);
    double elapsed=(double)(end.tv_sec-start.tv_sec)+(end.tv_nsec-start.tv_nsec)*1e-9;
    int logs=dump_chunks(logfd,argv[1],"log");int answers=dump_chunks(answer,argv[1],"answer");
    int rc=WIFEXITED(status)?WEXITSTATUS(status):128+WTERMSIG(status);
    char path[4096];snprintf(path,sizeof(path),"%s.status.json",argv[1]);
    FILE *out=fopen(path,"w");if(!out) fail("open status");
    fprintf(out,"{\"tool_returncode\":%d,\"requested_signal\":%d,\"seconds\":%.6f,\"input_bytes\":%lld,\"log_parts\":%d,\"answer_parts\":%d,\"output_memfd_limit_bytes\":67108864,\"artifact_chunk_bytes\":1400000}\n",rc,(int)requested_signal,elapsed,bytes,logs,answers);
    fclose(out);
    printf("msolve rc=%d, elapsed=%.3f, log_parts=%d, answer_parts=%d\n",rc,elapsed,logs,answers);
    return rc;
}
