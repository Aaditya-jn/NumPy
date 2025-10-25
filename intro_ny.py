"""
NumPy - Pyhton library to quickly handle large numbers of data using ARRAYS not list

We have to understand first - Whyy numpy?

So let's take a data for the avg of temperature of five cities ->

"""

temp = [31.8, 36, 38, 30, 34]

total = 0
for i in temp:
    total += i
    
avg = (total / len(temp))
print(avg)

"""

We get the desired output - 39.6
But what if it is not five cities but 50 cities or 100 cities or 1 million cities??

Python can calculate it too, but this process is not a good option to calculate for a million
cities and it will take so much time plus it is not memory efficient

So NumPy was created to solve this problem, especially arrays to handle large numbers

So solving the problem with NumPy ->

"""

import numpy as np

temperatures = np.array([31.8, 36, 38, 30, 34])
average = np.mean(temperatures)
print(f'average is {average}')

"""

So by running above code, we get the same output, but it is way more faster, memory efficient
and does not use loops.

Also through this process, millions of data can be handled through python very easily.
Because of this, we use easy math expressions.

"""


python_list = [1, 2, 3, 4, 5]
print(python_list)
# Output - [1, 2, 3, 4, 5]

import numpy as np
numpy_array = np.array([1, 2, 3, 4, 5])
print(numpy_array)
# Output - [1 2 3 4 5]

# Hence memory efficient as no commas in the output.This was one example

# In numpy array, elements of same data type are used







