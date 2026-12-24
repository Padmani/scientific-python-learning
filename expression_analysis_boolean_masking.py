import numpy as np

variant_ids = np.array([
    "V1", "V2", "V3", "V4", "V5",
    "V6", "V7", "V8", "V9", "V10"
])

depth = np.array([
    35, 12, 50, 8, 25,
    60, 0, 42, 18, 30
])

quality = np.array([
    45, 25, 60, 15, 35,
    55, 10, 40, 28, 32
])

allele_frequency = np.array([
    0.45, 0.12, 0.50, 0.03, 0.25,
    0.48, 0.0, 0.35, 0.08, 0.20
])


def analyse_variants(variant_ids, depth, quality, allele_frequency):
    depth_mask = depth >= 20
    quality_mask = quality >= 30
    allele_frequency_mask = allele_frequency >= 0.10
    passing_variants = depth_mask & quality_mask & allele_frequency_mask
    failing_variants = ~passing_variants

    passing_variants_ids = variant_ids[passing_variants]
    failing_variants_ids = variant_ids[failing_variants]

    depth_passing = depth[passing_variants]
    quality_passing = quality[passing_variants]
    allele_frequency_passing = allele_frequency[passing_variants]

    classification = np.where(passing_variants, "Pass", "Fail")

    total_variants = len(variant_ids)
    passing_count = np.sum(passing_variants)
    failing_count = total_variants - passing_count
    passing_percentage = (passing_count / total_variants) * 100
    failing_percentage = (failing_count / total_variants) * 100

    mean_depth = np.mean(depth_passing) 
    mean_quality = np.mean(quality_passing) 
    mean_allele_frequency = (
        np.mean(allele_frequency_passing)
    )

    failing_indices = np.where(failing_variants)[0]

    return {
        "classification": classification,
        "passing_ids": passing_variants_ids,
        "failing_ids": failing_variants_ids,
        "total_variants": total_variants,
        "passing_count": passing_count,
        "failing_count": failing_count,
        "passing_percentage": passing_percentage,
        "failing_percentage": failing_percentage,
        "mean_passing_depth": mean_depth,
        "mean_passing_quality": mean_quality,
        "mean_passing_allele_frequency": mean_allele_frequency,
        "failing_indices": failing_indices
    }


results = analyse_variants(
    variant_ids,
    depth,
    quality,
    allele_frequency
)

# Write assertions
#The classification array has the same shape as variant_ids
assert results["classification"].shape == variant_ids.shape
#Passing and failing counts sum to the total number of variants
assert results["passing_count"] + results["failing_count"] == results["total_variants"]
#Passing and failing percentages sum to 100%
assert np.isclose(results["passing_percentage"] + results["failing_percentage"], 100.0)
#All passing variants satisfy the depth threshold.
passing_mask = results["classification"] == "Pass"
assert np.all(depth[passing_mask] >= 20)
#All passing variants satisfy the quality threshold
assert np.all(quality[passing_mask] >= 30)
#All passing variants satisfy the allele-frequency threshold.
assert np.all(allele_frequency[passing_mask] >= 0.10)
#No variant belongs to both passing and failing categories.
assert np.intersect1d(results["passing_ids"], results["failing_ids"]).size == 0

print(f"Results: {results}")
print("All assertions passed successfully.")
