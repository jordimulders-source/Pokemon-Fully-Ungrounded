import numpy as np
a=np.load('ek3_raw.npy'); SH=np.load('scherf_lab.npy')
C=' 123456789abcdefg'
print('    '+''.join(str(x%10) for x in range(64)))
for y in range(4,40):
    print('%2d  '%y+''.join(C[SH[y,x]] if SH[y,x] else ('#' if a[y,x] else '.') for x in range(64)))
