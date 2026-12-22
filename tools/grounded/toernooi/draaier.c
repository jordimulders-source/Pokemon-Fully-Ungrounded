// Toernooidraaier: voert de toernooi-ROM uit als gewoon ARM-programma onder qemu-arm (JIT), zonder GBA-emulatie.
// qemu-arm -B 0x100000000 draaier rom.gba staat.bin <jobs gTourJobs> <num> <done> <hook>; stdin: u32 n + n*72 bytes; stdout: n*72 bytes.
typedef unsigned u32;typedef unsigned char u8;
static long sc(long n,long a,long b,long c,long d,long e,long f){register long r7 asm("r7")=n,r0 asm("r0")=a,r1 asm("r1")=b,r2 asm("r2")=c,r3 asm("r3")=d,r4 asm("r4")=e,r5 asm("r5")=f;asm volatile("svc 0":"+r"(r0):"r"(r7),"r"(r1),"r"(r2),"r"(r3),"r"(r4),"r"(r5):"memory");return r0;}
static u32 J,N,D,num;
static void weg(int c){sc(1,c,0,0,0,0,0);}
static int lees(u32 fd,u32 p,u32 n){u32 g=0;while(g<n){long r=sc(3,fd,p+g,n-g,0,0,0);if(r<=0)return 0;g+=r;}return 1;}
static void schrijf(u32 p,u32 n){while(n){long r=sc(4,1,p,n,0,0,0);if(r<=0)weg(9);p+=r;n-=r;}}
static void kaart(u32 b,u32 n){if((u32)sc(192,b,n,7,0x32,-1,0)!=b)weg(8);}
static void hook(void){static u32 g;if(num)schrijf(J,num*72);if(!lees(0,(u32)&g,4))weg(0);num=g;if(!lees(0,J,num*72))weg(7);*(volatile u32*)D=0;*(volatile u32*)N=num;}
static u32 hex(char*s){u32 v=0;for(;*s;s++)v=v*16+(*s<='9'?*s-'0':*s-'a'+10);return v;}
static u32 rg[17];
void begin(u32*sp){char**av=(char**)(sp+1);
 kaart(0,0x4000);kaart(0x2000000,0x40000);kaart(0x3000000,0x8000);kaart(0x4000000,0x1000);kaart(0x5000000,0x1000);kaart(0x6000000,0x20000);kaart(0x7000000,0x1000);kaart(0x8000000,0x2000000);kaart(0xE000000,0x10000);
 u32 f=sc(5,(u32)av[1],0,0,0,0,0);if(!lees(f,0x8000000,0x2000000))weg(6);sc(125,0x8000000,0x2000000,5,0,0,0);
 f=sc(5,(u32)av[2],0,0,0,0,0);lees(f,(u32)rg,68);lees(f,0x2000000,0x40000);lees(f,0x3000000,0x8000);lees(f,0x4000000,0x400);lees(f,0x5000000,0x400);lees(f,0x6000000,0x18000);lees(f,0x7000000,0x400);
 J=hex(av[3]);N=hex(av[4]);D=hex(av[5]);*(u32*)hex(av[6])=(u32)hook;
 asm volatile("mov lr,%0\nldr r0,[lr,#64]\nmsr cpsr_f,r0\nldmia lr!,{r0-r12}\nldr sp,[lr],#4\nadd lr,lr,#4\nldr lr,[lr]\nbx lr"::"r"(rg));}
asm(".globl _start\n_start:\nmov r0,sp\nb begin");
