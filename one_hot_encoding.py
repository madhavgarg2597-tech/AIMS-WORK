import numpy as np 
import pandas as pd

dataset = { "ranks": ["peon", "teacher", "vice principal", "principal", "chairperson", "peon", "teacher"] }
data = pd.DataFrame(dataset)

categories = []
for x in data["ranks"]:
    if x not in categories:
        categories.append(x)



for category in categories:
    encoded = []
    for x in data["ranks"]:
        if x == category:
            encoded.append(1)
        else: 
                encoded.append(0)
    data[category] = encoded
print(data)