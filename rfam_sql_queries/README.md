# Rfam Database SQL Queries

This repository contains SQL queries and answers for the Rfam public database analysis.

## Database Connection Details

- **Host**: mysql-rfam-public.ebi.ac.uk
- **User**: rfamro
- **Password**: (none)
- **Port**: 4497
- **Database**: Rfam

## Connection Command

```bash
mysql --user rfamro --host mysql-rfam-public.ebi.ac.uk --port 4497 --database Rfam
```

## Questions and Answers

### a) Tiger Species in Taxonomy Table

**Question**: How many types of tigers can be found in the taxonomy table? What is the "ncbi_id" of the Sumatran Tiger?

- **Answer**: See `question_a_tigers.sql`

### b) Connecting Columns Between Tables

**Question**: Find all the columns that can be used to connect the tables in the given database.

- **Answer**: See `question_b_connecting_columns.md`

### c) Rice with Longest DNA Sequence

**Question**: Which type of rice has the longest DNA sequence?

- **Answer**: See `question_c_rice_longest_sequence.sql`

### d) Paginated Family Results

**Question**: Paginate family names and their longest DNA sequences (page 9, 15 results per page, length > 1,000,000, descending order).

- **Answer**: See `question_d_pagination.sql`

## Database Schema Overview

The main tables in the Rfam database are:

- **family**: Rfam families and family-specific information
- **rfamseq**: All analyzed sequences including INSDC accessions
- **full_region**: Sequences annotated with Rfam families
- **clan**: Description of all Rfam clans
- **clan_membership**: List of Rfam families per clan
- **taxonomy**: NCBI taxonomy identifiers

For more information, visit: https://docs.rfam.org/en/latest/database.html
