import pandas as pd
import numpy as np
import matplotlib.pyplot as fig

tab = pd.read_excel("vale3.xlsx")
y = tab['Close'].values
n = len(y)
x = np.arange(0, n, 1)

ret = (y[1:n] - y[0:n-1])/y[0:n-1]

fig.subplot(221)
fig.plot(x,y, '-b')

fig.subplot(222)
fig.subplot(ret)

fig.subplot(223)
fig.hist(ret, bins = 10)

med = np.mean(ret)
desv = np.std(ret)

otim = med + 2*desv/np.sqrt(n)
pessim = med - 2*desv/np.sqrt(n)

print('resu otimista e pessimista: ' , otim, pessim)


