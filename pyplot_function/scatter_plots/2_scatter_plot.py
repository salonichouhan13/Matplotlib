import matplotlib.pyplot as plt

#scatterplot
plt.scatter([1,2,3],[50,55,60],color="green",label="Class a")
plt.scatter([1,2,3],[70,75,80],color="blue",label="Class a")
plt.xlabel("hours stidied")
plt.ylabel("exam score")
plt.title("Comparison of teo classes")
plt.legend()
plt.grid(True)
plt.show()