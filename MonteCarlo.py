#                  SIMULACAO MC

'descobrir tendencia'
'diferença entre tendencia e preços'
'calcular média e desv padrão das diferenças'
'gerar simulação: Sim. = reta + aleatório'

import pandas as pd
import matplotlib.pyplot as fig
import numpy as np

tab = pd.read_excel("vale3.xlsx")
y = tab['Close'].values
n =len(y)
x = np.arange(0, n, 1)

coef = np.polyfit(x,y,1)
reta = coef[0]*x + coef[1]

dif = y - reta

fig.subplot(221)
fig.plot(x, y,'-b', x, reta, '--r')
fig.subplot(222)
fig.plot(dif)
fig.subplot(224)
fig.hist(dif, bins=10)

fig.show()

med = np.mean(dif)
desv = np.std(dif)

'a partir daqui vou pôr os ultimos valores das simulacoes'
'e simular'

lista = []
fig.subplot(223)
for i in range(10):
    sim = reta + np.random.normal(med, desv, n)
    lista.append(sim[-1])
    fig.plot(x, sim)
fig.plot(x, y, '-k')

'agora farei cenário positivo e negativo'

lista = np.array(lista)
med = np.mean(lista)
desv = np.std(lista)

otim = med + 2*desv/np.sqrt(len(lista))
pessim = med - 2*desv/np.sqrt(len(lista))

print('### previsões de preços ###')
print('cenario otimista: ', otim)
print('cenário feminista: ', pessim)

