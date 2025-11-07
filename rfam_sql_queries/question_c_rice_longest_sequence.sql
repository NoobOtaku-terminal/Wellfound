-- Which type of rice has the longest DNA sequence?
SELECT 
    tx.species as rice_type,
    rf.length as sequence_length
FROM rfamseq rf
JOIN taxonomy tx ON rf.ncbi_id = tx.ncbi_id
WHERE tx.tax_string LIKE '%Oryza%' 
   OR tx.species LIKE '%Oryza%'
ORDER BY rf.length DESC
LIMIT 1;
