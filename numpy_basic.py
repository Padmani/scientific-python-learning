#Calculate percentage of amino acids using numpy

import numpy as np

total_aa = np.array([300, 250, 400, 500])          #array created for total amino acids
mutated_aa = np.array([45, 25, 80, 100])          # array created for mutated amino acids

percentage = (mutated_aa / total_aa) * 100        #calculating percentage using vectorization

print(percentage)



# print attributes

import numpy as np

a = np.array([100, 200, 300, 400])

print(a.shape)
print(a.ndim)
print(a.size)
print(a.dtype)


#2
import numpy as np

weights = np.array([25.5, 30.2, 45.8, 60.0, 18.5])


print(weights)
print(weights.shape)
print(weights.ndim)
print(weights.size)
print(weights.dtype)
print(weights[2])


#3 Analyzing gene-expression
import numpy as np

expression = np.array([12, 18, 25, 10, 35, 20])

total_expression = np.sum(expression)
mean_expression = np.mean(expression)
min_expression = np.min(expression)
max_expression = np.max(expression)

expression_range = max_expression - min_expression

print(f"Sum of expression values: {total_expression}")
print(f"Mean expression: {mean_expression}")
print(f"Minimum expression: {min_expression}")
print(f"Maximum expression: {max_expression}")
print(f"Expression range: {expression_range}")



# gene_expression analysis 
import numpy as np

total_reads = np.array([1000, 2000, 1500, 800, 1200])
mapped_reads = np.array([850, 1400, 1350, 400, 960])

mapping_percentage = (mapped_reads/total_reads)*100
mean_mapping_percentage = np.mean(mapping_percentage)
min_mapping_percentage = np.min(mapping_percentage)
max_mapping_percentage = np.max(mapping_percentage)
range_mapping_percentage = max_mapping_percentage-min_mapping_percentage
mapping_percentage_shape = mapping_percentage.shape
mapping_percentage_size = mapping_percentage.size
mapping_percentage_dtype = mapping_percentage.dtype
mapping_percentage_index = mapping_percentage[2]

print(f"Mapping percentages: {mapping_percentage}")
print(f"Mean mapping percentage: {mean_mapping_percentage}")
print(f"Minimum mapping percentage: {min_mapping_percentage}")
print(f"Maximum mapping percentage: {max_mapping_percentage}")
print(f"Mapping percentage range: {range_mapping_percentage}")
print(f"Shape: {mapping_percentage_shape}")
print(f"Size: {mapping_percentage_size}")
print(f"Data type: {mapping_percentage_dtype}")
print(f"Sample S3 mapping percentage: {mapping_percentage_index}")
