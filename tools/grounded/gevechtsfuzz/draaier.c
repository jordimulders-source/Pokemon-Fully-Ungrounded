// Fuzzdraaier: zet voor elk gevecht het hele geheugen terug, zodat een gevecht alleen van zijn seed afhangt.
typedef unsigned u32;typedef unsigned char u8;
static long sc(long n,long a,long b,long c,long d,long e,long f){register long r7 asm("r7")=n,r0 asm("r0")=a,r1 asm("r1")=b,r2 asm("r2")=c,r3 asm("r3")=d,r4 asm("r4")=e,r5 asm("r5")=f;asm volatile("svc 0":"+r"(r0):"r"(r7),"r"(r1),"r"(r2),"r"(r3),"r"(r4),"r"(r5):"memory");return r0;}
static u32 J,N,D,H,F;
static void weg(int c){sc(1,c,0,0,0,0,0);}
static int lees(u32 fd,u32 p,u32 n){u32 g=0;while(g<n){long r=sc(3,fd,p+g,n-g,0,0,0);if(r<=0)return 0;g+=r;}return 1;}
static void schrijf(u32 p,u32 n){while(n){long r=sc(4,1,p,n,0,0,0);if(r<=0)weg(9);p+=r;n-=r;}}
static void kaart(u32 b,u32 n){if((u32)sc(192,b,n,7,0x32,-1,0)!=b)weg(8);}
static u32 hex(char*s){u32 v=0;for(;*s;s++)v=v*16+(*s<='9'?*s-'0':*s-'a'+10);return v;}
static u32 rg[17];static u32 stk[4096];static u32 uit[600];
static void sig(int s,void*i,u32*uc){u32*r=uc+5+3;u32 k;for(k=0;k<16;k++)uit[k]=r[k];u32 sp=r[13];for(k=0;k<500;k++)uit[16+k]=(sp+4*k<0x3008000&&sp>=0x3000000)?*(u32*)(sp+4*k):0;sc(4,2,(u32)uit,516*4,0,0,0);weg(77);}
asm("rst:\nmov r7,#173\nsvc 0");extern void rst();
static u32 stapel[4096];
static u32 st[(0x40000+0x8000+0x400+0x400+0x18000+0x400)/4];
static u8 job[72];
static void kop(u32 d,u32*s,u32 n){u32*q=(u32*)d;for(n/=4;n;n--)*q++=*s++;}
void hook(void);
void start(void){
 if(!lees(0,(u32)job,72))weg(0);
 u32*s=st;kop(0x2000000,s,0x40000);s+=0x10000;kop(0x3000000,s,0x8000);s+=0x2000;kop(0x4000000,s,0x400);s+=0x100;kop(0x5000000,s,0x400);s+=0x100;kop(0x6000000,s,0x18000);s+=0x6000;kop(0x7000000,s,0x400);
 kop(J,(u32*)job,72);*(volatile u32*)N=1;*(volatile u32*)D=0;*(u32*)H=(u32)hook;
 asm volatile("mov lr,%0\nldr r0,[lr,#64]\nmsr cpsr_f,r0\nldmia lr!,{r0-r12}\nldr sp,[lr],#4\nadd lr,lr,#4\nldr lr,[lr]\nbx lr"::"r"(rg));}
void klaar(void){schrijf(J,72);start();}
__attribute__((naked)) void hook(void){asm("ldr sp,=stapeltop\nldr sp,[sp]\nb klaar\n.ltorg");}
u32 stapeltop=(u32)(stapel+4090);
void begin(u32*sp){char**av=(char**)(sp+1);
 kaart(0,0x4000);kaart(0x2000000,0x40000);kaart(0x3000000,0x8000);kaart(0x4000000,0x1000);kaart(0x5000000,0x1000);kaart(0x6000000,0x20000);kaart(0x7000000,0x1000);kaart(0x8000000,0x2000000);kaart(0xE000000,0x10000);
 u32 f=sc(5,(u32)av[1],0,0,0,0,0);if(!lees(f,0x8000000,0x2000000))weg(6);sc(125,0x8000000,0x2000000,5,0,0,0);
 f=sc(5,(u32)av[2],0,0,0,0,0);lees(f,(u32)rg,68);lees(f,(u32)st,sizeof st);
 {u32 ss[3]={(u32)stk,0,sizeof stk};sc(186,(u32)ss,0,0,0,0,0);u32 sa[5]={(u32)sig,0x0C000004,(u32)rst,0,0};sc(174,11,(u32)sa,0,8,0,0);sc(174,4,(u32)sa,0,8,0,0);sc(174,7,(u32)sa,0,8,0,0);}J=hex(av[3]);N=hex(av[4]);D=hex(av[5]);H=hex(av[6]);start();}
asm(".globl _start\n_start:\nmov r0,sp\nb begin");
