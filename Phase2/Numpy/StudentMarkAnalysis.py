import numpy as np
from numpy.ma.extras import average

marks = np.random.randint(40, 101, size=(40, 3))
print(marks)
print("Total Marks of Each Student : " , np.sum(marks,axis=1))
print("Average Marks of each student : " , np.average(marks,axis=1))
print("Highest:", np.max(marks))
print("Lowest:", np.min(marks))
subject_avg = np.mean(marks, axis=0)

print(subject_avg)

avg = np.average(marks,axis=1)
top_index = np.argmax(avg)

print("Top Student:", top_index + 1)
