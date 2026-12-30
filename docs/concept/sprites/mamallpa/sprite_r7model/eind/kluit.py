import sys,numpy as np; from PIL import Image
for f in sys.argv[1:]:
    a=np.array(Image.open(f)); H,W=a.shape; seen=np.zeros_like(a,bool); n={1:0,2:0,3:0}
    for y in range(H):
        for x in range(W):
            if seen[y,x] or a[y,x] in (0,1,2,6) : continue
            st=[(y,x)]; seen[y,x]=1; c=0
            while st:
                cy,cx=st.pop(); c+=1
                for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
                    yy,xx=cy+dy,cx+dx
                    if 0<=yy<H and 0<=xx<W and not seen[yy,xx] and a[yy,xx]==a[y,x]: seen[yy,xx]=1; st.append((yy,xx))
            if c<=3: n[c]+=1
    print(f,'vlakjes van 1/2/3 px (vultinten):',n)
