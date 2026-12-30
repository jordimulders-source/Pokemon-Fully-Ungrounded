import numpy as np,sys; from toon import rgb
from PIL import Image
A=np.load(sys.argv[1]); y0,y1,x0,x1=map(int,sys.argv[3:7]); s=int(sys.argv[7]) if len(sys.argv)>7 else 14
rgb(A[y0:y1,x0:x1],s).save(sys.argv[2])
