#plt.pie(value,labels="label list",color="color_list",autopct="%1.1f%%")
#1.1f = one digit before deciaml one digit after decimal
#%% = display perc symbol
import matplotlib.pyplot as plt
regions = ["north","south","east","waste"]
revenue = [3000,2000,1500,1000]
plt.pie(revenue,labels=regions,autopct="%1.1f%%",colors=["yellow","orange","blue","lightgreen"] )
plt.title("revenue contibution by regions")
plt.show()


