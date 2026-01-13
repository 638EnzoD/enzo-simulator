import numpy as np
import matplotlib.pyplot as fig
import pandas as pd

tab = pd.read_excel('vale3.xlsx')
y = tab['Close'].values
x = np.arange(0,len(y), 1)

coef = np.polyfit(x,y,1)
reta = coef[0]*x + coef[1]
dif = y - reta

med = np.mean(dif)
desv = np.std(dif, ddof=0)

fig.subplot(221)
fig.plot(x,y, '-b', x, reta, '--r')

fig.subplot(222)
fig.plot(dif)

fig.subplot(224)
fig.hist(dif, bins = 10)


a = []

fig.subplot(223)
for i in range(4):
    sim = reta + np.random.normal(med, desv, len(x))
    a.append(sim[-1])
    fig.plot(sim)
fig.plot(x,y, '-k')

a = np.array(a)
med = np.mean(a)
desv = np.std(a, ddof=0)

ot= med + 2*desv/np.sqrt(len(y))
pes= med - 2*desv/np.sqrt(len(y))

print('cenario top: ', ot,'e o bosta: ', pes)

