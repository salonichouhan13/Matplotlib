# a scatter plot is the graph where each point represent one obeservation with two values
# valus are x,y

#plt.scatter(x,y,color="colorname",marker="marker style",label="label name")

import matplotlib.pyplot as plt
hours_studies=[1,2,3,4,5,6,7,8]
exam_scores=[50,55,60,65,70,75,80,85]

#scatterplot
plt.scatter(hours_studies,exam_scores,color="green",marker="o",label="student data")
plt.xlabel("hours studied")
plt.ylabel("exam score")
plt.title("relationship between study time and exam scores")
plt.legend()
plt.grid(True)
plt.show()