#savefig("filename.extension",dpi=value,bbox_inches="tight")
import matplotlib.pyplot as plt
x = [1,2,3,4]
y = [10,20,14,25]
#create plot
plt.plot(x,y,color="blue",marker="o")
plt.title("simple line plot")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
#save figure
plt.savefig("line_Plot.png",dpi=300,bbox_inches="tight")
plt.show()