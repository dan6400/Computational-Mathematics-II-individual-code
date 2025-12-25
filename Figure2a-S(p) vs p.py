import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import label, sum_labels

#Parameters
M=500
L=1000
p_vals = np.linspace(0.5,0.59,10)

#Find average cluster size for each system size L and occupation probability
SP = np.zeros(len(p_vals))
for i in range(len(p_vals)):
    p = p_vals[i]
     #To see my code progess
    print("p =", p)
    S = 0
    Sn = 0
    #line 17-22 from 'Percolation theory using Python'
    for j in range(M):
        z = np.random.rand(L, L)
        m = z < p
        lw, num = label(m)
        if num > 0:
            areas = sum_labels(m, lw, np.arange(1, num + 1))
            # remove largest (spanning) cluster
            imax = np.argmax(areas)
            areas = np.delete(areas, imax)
            if len(areas) > 0:
                S += np.sum(areas**2)
                Sn += np.sum(areas)
        if Sn > 0:
            SP[i] = S / Sn
        else:
            SP[i] = np.nan
    #x val is p-p_c
    P=0.59275-p_vals

#line of best fit removing outlier
A= np.polyfit(np.log(P[:-2]), np.log(SP[:-2]), 1)
y = A[0]
print("gamma =", y)

#plot
plt.loglog(P, SP, 'o', label='data')
P_fit = np.linspace(P[0], P[-1], 200)
S_fit = np.exp(A[1]) * P_fit**A[0]
plt.loglog(P_fit, S_fit, '-', label='fit')

plt.xlabel('log($p-p_c$)', fontsize = 25)
plt.ylabel('log($S(p)$)', fontsize = 25)
plt.yticks([10**(1.5),10**(2.5),10**(3.5),10**(4.5)],['1.5','2.5','3.5','4.5'],fontsize=25)
plt.xticks([10**(-2.5), 10**(-2), 10**(-1.5), 10**(-1)],['-2.5', '-2', '-1.5', '-1'], fontsize=25)

plt.legend(fontsize=25)
plt.show()