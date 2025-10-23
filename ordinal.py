import numpy as np
import pandas as pd

dataset = { "ranks": ["peon", "teacher", "vice principal", "principal", "chairperson", "peon", "teacher"] }

data = pd.DataFrame(dataset)

order = ["peon", "teacher", "vice principal", "principal", "chairperson"]

encoding = []
for rank in data["ranks"]:
    rank_order =  order.index(rank)
    encoding.append(rank_order)
data["encoding"] = encoding
print(data)

