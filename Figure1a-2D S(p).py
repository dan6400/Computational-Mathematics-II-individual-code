import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import label, sum_labels

# Parameters
M=500
L_vals=[200,300,400,500]
p_vals=np.linspace(0.5, 0.7, 50)

#Find average cluster size for each system size L and occupation probability
SP=np.zeros(len(p_vals))
for a in range(len(L_vals)):
    L=L_vals[a]
    for i in range(len(p_vals)):
        p = p_vals[i]
        #to see my code progess
        print("L =", L, "p =", p)
        
        S=0
        Sn=0
        #line 21-27 from 'Percolation theory using Python'
        for j in range(M):
            z=np.random.rand(L, L)
            m=z<p
            lw,num=label(m)
            
            if num>0:
                areas=sum_labels(m, lw, np.arange(1, num + 1))
                
                # remove largest (spanning) cluster
                imax=np.argmax(areas)
                areas=np.delete(areas, imax)
                
                if len(areas) > 0:
                    S+=np.sum(areas**2)
                    Sn+=np.sum(areas)
        if Sn>0:
            SP[i]=S/Sn
        else:
            SP[i]=np.nan
    #plot graph
    plt.plot(p_vals, SP, label=f"L = {L}")

plt.xlabel("$p$",fontsize=25)
plt.ylabel("$S(p)\\times10^{3}$",fontsize=25)
plt.xticks([0.5,0.55,0.6,0.65,0.7],['0.5','0.55','0.6','0.65','0.7'],fontsize=25)
plt.yticks([0,1000, 2000, 3000, 4000,5000,6000],['0', '1', '2', '3','4','5','6'], fontsize=25)
plt.xlim(0.5, 0.7) 
plt.legend(fontsize=25)
plt.show()