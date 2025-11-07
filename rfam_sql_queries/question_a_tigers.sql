-- How many types of tigers can be found in the taxonomy table?
SELECT 
    COUNT(*) as number_of_tiger_types
FROM taxonomy
WHERE tax_string LIKE '%Panthera tigris%'
   OR species LIKE '%Panthera tigris%';

-- What is the ncbi_id of the Sumatran Tiger?
SELECT 
    ncbi_id,
    species
FROM taxonomy
WHERE species LIKE '%Panthera tigris sumatrae%'
   OR tax_string LIKE '%Panthera tigris sumatrae%';
