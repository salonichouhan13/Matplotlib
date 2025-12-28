#plt.plot(x,y, color = "colorname",line_style = "linestyle",linewidth = vlaue,marker = "marker symbol",label = "label name")

import matplotlib.pyplot as plt
months = [1,2,3,4]
# x horizontal axis
# y vertical axis  
sales = [1000,1500,1200,1800]

plt.plot(months,sales,color ="blue",linestyle="--",linewidth=2,marker="o",label="2025 sales data")
plt.xlabel("months")
plt.ylabel("sales per months!")
plt.grid(color="gray")
# plot lim
plt.xlim(1,4)
plt.ylim(0,2000)
plt.title("sales monthly report!")
plt.show()