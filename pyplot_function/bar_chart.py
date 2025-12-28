#plt.bar(x,height,color='',width='value',label='label name')
import matplotlib.pyplot as plt
product = ["A","B","C","D"]
sales = [1000,1500,800,1200]
plt.bar(product,sales,color='yellow',label="Sales 2025")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.title("product sales comparison")
plt.legend()
plt.show()
