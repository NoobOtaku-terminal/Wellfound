-- Page 9 with 15 results per page
SELECT 
    f.rfam_acc as family_accession_id,
    f.rfam_id as family_name,
    MAX(rf.length) as max_length
FROM family f
JOIN full_region fr ON f.rfam_acc = fr.rfam_acc
JOIN rfamseq rf ON fr.rfamseq_acc = rf.rfamseq_acc
WHERE fr.is_significant = 1
GROUP BY f.rfam_acc, f.rfam_id
HAVING MAX(rf.length) > 1000000
ORDER BY max_length DESC
LIMIT 15 OFFSET 120;
