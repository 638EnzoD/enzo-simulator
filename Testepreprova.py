import numpy as np
import matplotlib.pyplot as fig
import pandas as pd

tab = pd.read_excel('vale3.xlsx')
y = tab['Close'].values
x = np.arange(0, len(y), 1)

cof = np.polyfit(x,y,1)
reta = cof[0]*x + cof[1]
dif = y-reta
med = np.mean(dif)
desv = np.std(dif)

fig.subplot(211)
fig.plot(x,y, '-k')
for i in range(5):
    sim = reta + np.random.normal(med,desv,len(y))
    fig.plot(sim)
fig.plot(reta, '--r')

fig.subplot(212)
fig.hist(dif, bins=5, color = 'green')

