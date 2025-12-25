import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import label, sum_labels, generate_binary_structure

# Parameters
M=500
L_vals=[40, 60, 80, 100]
p_vals=np.linspace(0.25, 0.37, 40)

#3D system
structure=generate_binary_structure(3, 1)

#Find average cluster size for each system size L and occupation probability
SP=np.zeros(len(p_vals))
for a in range(len(L_vals)):
    L=L_vals[a]
    for i in range(len(p_vals)):
        p=p_vals[i]
        #To see my code progess
        print("L =", L, "p =", p)

        S=0
        Sn=0
        #line 23-30 from 'Percolation theory using Python'
        for j in range(M):
            z=np.random.rand(L, L, L)
            m=z < p
            lw, num=label(m, structure=structure)

            if num>0:
                areas=sum_labels(m, lw, np.arange(1, num + 1))

                # remove largest (spanning) cluster
                imax=np.argmax(areas)
                areas=np.delete(areas, imax)

                if len(areas)>0:
                    S+=np.sum(areas**2)
                    Sn+=np.sum(areas)

        if Sn>0:
            SP[i]=S/Sn
        else:
            SP[i]=np.nan
    #Plot graphs
    plt.plot(p_vals, SP, label=f"L = {L}")

plt.xlabel("$p$", fontsize=25)
plt.ylabel("$S(p) \\times 10^{2}$", fontsize=25)
plt.xlim(0.25, 0.37)
plt.xticks([0.25,0.28, 0.31, 0.34, 0.37],['0.25','0.28', '0.31', '0.34', '0.37'],fontsize=25)
plt.yticks([0, 300, 600, 900, 1200, 1500],['0', '3', '6', '9', '12', '15',],fontsize=25)
plt.legend(fontsize=25)
plt.show()