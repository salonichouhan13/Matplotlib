#plt.hist(data,bins="no of bins",color="colorname",edgecolor="colorname")
import matplotlib.pyplot as plt
scores = [45,67,89,90,20,33,48,95,47,29,30,49,66,92,42,44,65,77]
plt.hist(scores,bins=6,color="purple",edgecolor="black")
plt.xlabel("Score Range")
plt.ylabel("No of students!")
plt.title("score distribution of studendts ")
plt.show()
