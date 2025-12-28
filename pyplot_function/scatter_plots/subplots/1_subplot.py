#plt.subplot(nrows,ncolumns,index)

import matplotlib.pyplot as plt
x = [1,2,3,4]
y = [10,18,30,25]
#call subplot
plt.subplot(1,2,1) #1row,2clmn 1st subtplot
plt.plot(x,y)
plt.title("line chart")

plt.subplot(1,2,2) #1row,2clmn,2nd subplot
plt.bar(x,y)
plt.title("bar chart")

plt.show()
