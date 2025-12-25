import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import label, sum_labels

# Parameters
M =1000
L_vals = np.linspace(500, 1500, 11, dtype=int)
#p_c
p = 0.59275 

#Find average cluster size for each system size L
SP=np.zeros(len(L_vals))
for i in range(len(L_vals)):
    L = L_vals[i]
     #To see my code progess
    print("L =", L)
    S=0
    Sn=0
    #line 18-24 from 'Percolation theory using Python'
    for j in range(M):
        z = np.random.rand(L, L)
        m = z < p
        lw, num = label(m)
        if num > 0:
            areas = sum_labels(m, lw, np.arange(1, num + 1))
            imax = np.argmax(areas)
            areas = np.delete(areas, imax)
            if len(areas) > 0:
                S += np.sum(areas**2)
                Sn += np.sum(areas)

    if Sn > 0:
        SP[i] = S / Sn
    else:
        SP[i] = np.nan

#line of bestfit
A= np.polyfit(np.log(L_vals), np.log(SP), 1)
y = A[0] * 4/3
print("gradient =", A[0])
print("gamma =", y)

#Plot
plt.loglog(L_vals, SP, 'o', label='data')

L_fit = np.linspace(L_vals[0], L_vals[-1], 200)
S_fit = np.exp(A[1]) * L_fit**A[0]
plt.loglog(L_fit, S_fit, '-', label='fit')

ax = plt.gca()
ax.xaxis.set_minor_formatter(plt.NullFormatter())
ax.yaxis.set_minor_formatter(plt.NullFormatter())

plt.xlabel('$\log (L)$', fontsize=25)
plt.ylabel('$\log (S(p_c,L))$', fontsize=25)
plt.yticks([10**(3.7),10**(3.9),10**(4.1),10**(4.3),10**(4.5)],['3.7','3.9','4.1','4.3','4.5'],fontsize=25)
plt.xticks([10**(2.7), 10**(2.9), 10**(3.1)],['2.7', '2.9', '3.1'], fontsize=25)

plt.legend(fontsize=25)
plt.show()