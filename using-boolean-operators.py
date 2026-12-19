import numpy as np

coverage = np.array([95, 72, 48, 80, 65, 99, 50, 85])

results_gt_80 = coverage > 80
results_ge_80 = coverage >= 80
results_lt_50 = coverage < 50
results_eq_50 = coverage == 50
results_neq_80 = coverage != 80
shape = results_ge_80.shape
dimension = results_ge_80.ndim
size = results_ge_80.size
data_type = results_ge_80.dtype

print(f"Coverage > 80: {results_gt_80}")
print(f"Coverage >= 80: {results_ge_80}")
print(f"Coverage < 50: {results_lt_50}")
print(f"Coverage == 50: {results_eq_50}")
print(f"Coverage != 80: {results_neq_80}")

print(f"Shape: {shape}")
print(f"Dimensions: {dimension}")
print(f"Size: {size}")
print(f"Data type: {data_type}")
