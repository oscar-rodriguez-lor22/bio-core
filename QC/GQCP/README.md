# FASTA-Stats
A comand line tool built using Bio-Python for analysis of DNA and RNA sequences.

## How It Works
This tool processes sequences from a FASTA file input and provides entry information such as:
 - **Length:** The number of nucleotides contained in each file
 - **Scaffolds:** The number of sequences with no breaks 
 - **GC%:** Percentage of nucleotides that are either Guanine or Cytosine
 - **N%:** Percentage of nulcleotides that are marked as N
 - **N-50:** The length of the shortest scaffold such that all scaffolds of that length or longer sum to at least 50% of the total assembly length.
 - **L-50:** The count of the fewest number of scaffolds whose lengths, when summed, make up 50% of the total assembly length.

## Usage
Make sure to install all of the packages required to run this program listed in requirements.txt

**Running:**
To run the program just run the script from the terminal along with the path to your FASTA file.
```
python FASTA_Stats.py <flags> <path> 
```
Use the `--h` or `--help` flags for more information.

**Output:**
The script will print the results to the terminal, optionally results can also be written to a .md or .txt file.
