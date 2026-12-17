import numpy as np

arr = np.array([10, 25, 5, 40, 15])

print("Min:", np.min(arr))
print("Max:", np.max(arr))
print("Min Index:", np.argmin(arr))
print("Max Index:", np.argmax(arr))
print("Range:", np.ptp(arr))
print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Median:", np.median(arr))
print("Std Dev:", np.std(arr))
