
import sys
from collections import Counter

def read_fasta(filename):
    sequences = []
    header = None
    sequence = []

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):
                if header is not None:
                    sequences.append((header, "".join(sequence)))

                header = line[1:]
                sequence = []

            else:
                sequence.append(line.upper())

        if header is not None:
            sequences.append((header, "".join(sequence)))

    return sequences


def analyse_sequence(header, sequence):
    counts = Counter(sequence)

    length = len(sequence)
    a = counts["A"]
    t = counts["T"]
    g = counts["G"]
    c = counts["C"]

    valid_bases = a + t + g + c

    if valid_bases > 0:
        gc_content = ((g + c) / valid_bases) * 100
    else:
        gc_content = 0

    result = f"""
Sequence ID: {header}

Sequence Length: {length} bases

Base Composition:
A = {a}
T = {t}
G = {g}
C = {c}

Other/ambiguous bases = {length - valid_bases}

GC Content = {gc_content:.2f}%
"""

    return result


# Input FASTA file name
filename = "HBBsequence.fasta.txt"

try:
    sequences = read_fasta(filename)

except FileNotFoundError:
    print("Error: FASTA file not found.")
    print("Please check the file name and folder location.")
    sys.exit(1)

if not sequences:
    print("No FASTA sequences found.")
    sys.exit(1)

all_results = ""

for header, sequence in sequences:
    result = analyse_sequence(header, sequence)
    print(result)
    all_results += result

with open("output.txt", "w") as output:
    output.write(all_results)

print("Analysis completed!")
print("Results saved in output.txt")
