import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import label, sum_labels

# Parameters
M=1000
L_vals=[200,300,400,500]
p_vals=np.linspace(0.5, 0.7, 50)

#Finds rescaled S(p,L)
for a in range(len(L_vals)):
    L=L_vals[a]
    SP = np.zeros(len(p_vals))
    for i in range(len(p_vals)):
        p = p_vals[i]
        #To see my code progess
        print("L =", L, "p =", p)
        S = 0
        Sn = 0
        #line 20-26 from 'Percolation theory using Python'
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
    #plot using my gamma estimate
    plt.plot((p_vals-0.59275)*L**(3/4), SP*L**(-2.324*3/4), label=f"L = {L}")

plt.xlabel("$(p-p_c)L^{1/\\nu}$",fontsize=25)
plt.ylabel("$L^{-\\gamma/\\nu}S(p,L)\\times10^{-2}$",fontsize=25)
plt.xticks([-10,-5,0,5,10],fontsize=25)
plt.yticks([0,0.02,0.04, 0.06, 0.08,0.1,0.12],['0', '2', '4', '6','8','10','12'], fontsize=25)
plt.xlim(-10, 10) 
plt.legend(fontsize=25)
plt.show()
