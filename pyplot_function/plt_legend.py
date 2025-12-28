#ply.legent()
#plt.plot(x,y, color = "colorname",line_style = "linestyle",linewidth = vlaue,marker = "marker symbol",label = "label name")

import matplotlib.pyplot as plt
months = [1,2,3,4]
# x horizontal axis
# y vertical axis  
sales = [1000,2500,1200,1000]

plt.plot(months,sales,color ="blue",linestyle="--",linewidth=2,marker="o",label="2025 sales data")
plt.xlabel("months")
plt.ylabel("sales per months!")
plt.legend() #upperleft,lowerright (optinal)
plt.show()