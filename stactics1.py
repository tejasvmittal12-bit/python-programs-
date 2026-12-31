import pandas as pd
import numpy as np
import seaborn as sns
import statistics as stats
data = sns.load_dataset('iris')
data.dtypes
mean_sepal_length = np.mean(data['sepal_length'])
print("Mean Sepal Length: ", mean_sepal_length)
median_sepal_length = np.mean(data['sepal_length'])
print("Median Sepal Length: ", median_sepal_length)
mode_sepal_length = stats.mode(np.array(data['sepal_length']))
print("Mode Sepal Length: ", mode_sepal_length)