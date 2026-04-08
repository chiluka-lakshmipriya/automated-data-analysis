import pandas as pd 
import matplotlib.pyplot as plt 
# Read dataset 
data = pd.read_csv("students.csv") 
# Clean dataset 
data = data.drop_duplicates() 
data = data.fillna(0) 
# Analyze dataset 
summary = data.describe() 
print(summary) 
# Create graph 
summary.loc[['mean', 'min', 'max']].plot(kind='bar') 
plt.title("Results and Discussion") 
plt.savefig("result_graph.png") 
plt.show() 
# Save report 
summary.to_csv("report.csv")  
print("Report Generated Successfully")
