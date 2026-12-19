import numpy as np

coverage = np.array([95, 72, 48, 80, 65, 99, 50, 85])

sample_ids = np.array(["S1", "S2", "S3", "S4",
                       "S5", "S6", "S7", "S8"])

mask = coverage >= 80
coverage_mask = coverage[mask]
high_quality_samples = sample_ids[mask]

results_lt_50 = coverage < 50
coverage_lt_50 = coverage[results_lt_50]
low_quality_samples = sample_ids[results_lt_50]

Mean_high_quality_average = np.mean(coverage_mask)
Mean_overall_coverage = np.mean(coverage)

shape_high_quality = np.shape(coverage_mask)
Filtered_dimensions = coverage_mask.ndim
Filtered_size = np.size(coverage_mask) 

Original_coverage = coverage[:]



print(f"High-quality mask:{mask}")
print(f"High-quality coverage: {coverage_mask}")
print(f"High-quality samples: {high_quality_samples}")
print(f"Low-quality coverage:: {coverage_lt_50}")
print(f"Low-quality samples: {low_quality_samples}")
print(f"Mean high-quality coverage: {Mean_high_quality_average}")
print(f"Mean overall coverage: {Mean_overall_coverage}")
print(f"Filtered shape: {shape_high_quality}")
print(f"Filtered dimensions: {Filtered_dimensions}")
print(f"Filtered size: {Filtered_size}")
print(f"Original coverage: {Original_coverage}")

