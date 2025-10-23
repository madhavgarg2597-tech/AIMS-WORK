import pandas as pd
import numpy as np

data = pd.read_csv("imputation_data.txt")
print(data)


print("Enter 1 for mean imputation\n2 for median imputation\n3 for mode imputation")
imputation = int(input("Enter 1, 2 or 3: "))

if imputation == 1:
   mean_marks_nan = np.nanmean(data["Marks"])
   mean_age_nan = np.nanmean(data["Age"])
   imputed_marks = []
   for marks in data["Marks"]:
      if np.isnan(marks):
         imputed_marks.append(mean_marks_nan)
      else:
         imputed_marks.append(marks)     
   data["imputed_marks"] = imputed_marks
   imputed_age = []
   for age in data["Age"]:
      if np.isnan(age):
         imputed_age.append(mean_age_nan)
      else:
         imputed_age.append(age)     
   data["imputed_age"] = imputed_age

elif imputation == 2:
   median_marks_nan = np.nanmedian(data["Marks"])
   median_age_nan = np.nanmedian(data["Age"])
   imputed_marks = []
   for marks in data["Marks"]:
      if np.isnan(marks):
         imputed_marks.append(median_marks_nan)
      else:
         imputed_marks.append(marks)     
   data["imputed_marks"] = imputed_marks
   imputed_age = []
   for age in data["Age"]:
      if np.isnan(age):
         imputed_age.append(median_age_nan)
      else:
         imputed_age.append(age)     
   data["imputed_age"] = imputed_age

elif imputation == 3:
   mode_marks_nan = data["Marks"].mode()[0]
   mode_age_nan = data["Age"].mode()[0]
   imputed_marks = []
   for marks in data["Marks"]:
      if np.isnan(marks):
         imputed_marks.append(mode_marks_nan)
      else:
         imputed_marks.append(marks)     
   data["imputed_marks"] = imputed_marks
   imputed_age = []
   for age in data["Age"]:
      if np.isnan(age):
         imputed_age.append(mode_age_nan)
      else:
         imputed_age.append(age)     
   data["imputed_age"] = imputed_age
else: print("invalid command")
print(data)   

  


 

           
   



