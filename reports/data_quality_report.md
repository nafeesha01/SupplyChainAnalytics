Data Quality Observation #1

During normalization, 51 unique category_id values were identified, while only 50 unique category_name values existed.

Investigation revealed that the category name "Electronics" is associated with two different category IDs (13 and 37).

Since the dataset does not provide additional metadata to determine whether this is intentional or erroneous, the original values were preserved to maintain data integrity.