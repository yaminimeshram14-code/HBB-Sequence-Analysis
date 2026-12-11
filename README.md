# HBB-Sequence-Analysis
A bioinformatics training project covering sequence handling, database search and annotation, scripted analysis pipelines, and public dataset analysis through a capstone project. Includes practical work, Python scripts, results, and project summaries.

# HBB Sequence Analysis

## Project Overview
This project focuses on basic DNA sequence analysis using Python and Biopython. The human HBB (Haemoglobin Subunit Beta) gene sequence was obtained in FASTA format from the NCBI database.

## Aim
To read a FASTA sequence file and calculate basic sequence properties, including sequence length, GC content, and nucleotide composition.

## Dataset
- Gene: HBB (Haemoglobin Subunit Beta)
- Organism: Homo sapiens (Human)
- Database: NCBI
- File format: FASTA (.fasta.txt)

## Tools and Technologies
- Python
- Biopython
- Visual Studio Code
- FASTA format

## Analysis Performed
1. Read and parsed the FASTA file using a Python script.
2. Calculated the total sequence length.
3. Counted the number of A, T, G and C nucleotides.
4. Calculated GC content as a percentage.
5. Reported the nucleotide composition.

## How to Run
1. Download or clone this repository.
2. Make sure Python is installed.
3. Install Biopython using:

   `pip install biopython`

4. Keep the FASTA file and Python script in the appropriate project folder.
5. Run the Python script:

   `python seq.analysis.py`

## Output
The script generates basic sequence analysis results, including:
- Sequence length
- GC content
- Nucleotide composition

## Conclusion
This project demonstrates basic DNA sequence handling and analysis using Python. It provides an introduction to computational analysis of biological sequences.
