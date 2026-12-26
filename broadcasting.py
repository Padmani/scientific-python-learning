import numpy as np

gene_ids = np.array(["G1", "G2", "G3", "G4"])

sample_ids = np.array(["S1", "S2", "S3", "S4", "S5"])

expression = np.array([
    [10, 20, 30, 40],
    [15, 25, 35, 45],
    [12, 22, 32, 42],
    [18, 28, 38, 48],
    [20, 30, 40, 50]
])

New_expression = 2 *expression 

add_expression = expression + 5
correction_factors = np.array([1.0, 0.5, 2.0, 1.5])

corrected_expression = expression * correction_factors

background_expression = np.array([2, 4, 6, 8])

subtracted_expression = expression - background_expression

mean_corrected_expression_gene = np.mean(corrected_expression, axis=0)

mean_corrected_expression_sample = np.mean(corrected_expression, axis=1)

extract_corrected_expression_G3 = corrected_expression[:, 2]

assert expression.shape == corrected_expression.shape
assert mean_corrected_expression_gene.shape == (4,)
assert mean_corrected_expression_sample.shape == (5,)
assert np.allclose(
    corrected_expression[0],
    [10.0, 10.0, 60.0, 60.0]
)

assert np.allclose(
    mean_corrected_expression_gene,
    [15.0, 12.5, 70.0, 67.5]
)



print("Size:", expression.size)
print("Shape:", expression.shape)
print("Data Type:", expression.dtype)
print("Dimensions:", expression.ndim)
print("New Expression:")
print(New_expression)
print("Add Expression:")
print(add_expression)
print("Corrected Expression:")
print(corrected_expression)
print("Subtracted Expression:")
print(subtracted_expression)
print("Mean of Corrected Expression (by Gene):")
print(mean_corrected_expression_gene)
print("Mean of Corrected Expression (by Sample):")
print(mean_corrected_expression_sample)
print("Extracted Corrected Expression for Gene 3:")
print(extract_corrected_expression_G3)
print(f"Shapes - Corrected Expression: {corrected_expression.shape}, Mean Corrected Expression (by Gene): {mean_corrected_expression_gene.shape}, Mean Corrected Expression (by Sample): {mean_corrected_expression_sample.shape}")
print("All assertions passed successfully.")
