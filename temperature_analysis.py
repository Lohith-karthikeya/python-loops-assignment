#Task-1
!pip3 install numpy
import numpy as np
temp_cel=np.array([22,25,28,24,26])
temp_far=np.round(temp_cel*1.8+32,1)
Average=np.average(temp_far)
print(f"Celsius: {temp_cel}")
print(f"Fahrenheit: {temp_far}")
print(f"Average: {Average}")

#Task-2
Scores=np.array([ 85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])
Shape=np.shape(Scores)
print(f"Shape: {Shape}")
total=len(Scores)
print(f"Total: {total}")
max=np.max(Scores)
min=np.min(Scores)
print(f"Highest Score: {max}")
print(f"Lowest: {min}")
Range=max-min
print(f"Range: {Range}")

#Task-3
import numpy as np
import time
test_arr=np.arange(1,50001)
test_list=list(range(1,50001))
start_time=time.time()
sum_arr=np.sum(test_arr)
numpy_time=time.time()-start_time
start_time=time.time()
sum_list=sum(test_list)
python_time=time.time()-start_time
print(f"Numpy Sum: {sum_arr}")
print(f"Python Sum: {sum_list}")
print(f"Numpy Time: {numpy_time:.5f}")
print(f"Python Time: {python_time:.5f}")
print(f"Numpy is {python_time/numpy_time} times faster than Python")