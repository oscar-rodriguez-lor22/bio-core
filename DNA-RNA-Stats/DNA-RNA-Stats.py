import os
import sys
from Bio import SeqIO
from Bio.Seq import Seq
from os.path import isfile
from rich.text import Text
from rich.table import Table
from rich.panel import Panel
from rich.console import Console
from Bio.SeqUtils import gc_fraction

console = Console()

## Files/Directories
def FileExistsAndIsFasta(filePath):
    valid_extensions = ['.fasta', '.fa', '.fna', '.fas']
    _, extension = os.path.splitext(filePath)

    if not os.path.isfile(filePath):
        console.print(f"[bold red]Error: [/bold red] [italic] file ({filePath}) could not be found.")
        return False
    if not extension.lower() in valid_extensions:
        console.print(f"[bold red]Error: [/bold red] [italic] file ({filePath}) does not have the correct extension (either .fasta, .fa, .fna or .fas)")
        return False
    else:
        return True

def ReturnFileStats(filePath):
    file_name = os.path.basename(filePath)
    n_occurences = 0
    gc_occurences = 0
    seq_lengths = []

    seq_length = 0
    seq_scaffolds = 0
    seq_n_percentage = 0
    seq_gc_percentage = 0
    n50 = 0
    l50 = 0

    for record in SeqIO.parse(filePath, "fasta"):
        seq_scaffolds += 1
        seq_length += len(record.seq)
        gc_occurences += record.count("G") + record.count("C")
        n_occurences += record.count("N")
        seq_lengths.append(len(record.seq))
    
    seq_lengths.sort(reverse=True)
    s = 0
    for length in seq_lengths:
        s += length
        l50 += 1
        if s >= (seq_length / 2):
            n50 = length
            break    

    seq_n_percentage = "{:.3f}".format((n_occurences/seq_length) * 100)
    seq_gc_percentage = "{:.3f}".format((g_c_occurences/seq_length) * 100)
    return seq_length, seq_scaffolds, seq_gc_percentage, n50, l50, seq_n_percentage

# Output Formating and Displaying (Rich)
def DisplayFileStats(filePath):
    file_name = os.path.basename(filePath)
    # Table Formating
    table = Table(title="FASTA File Contents Summary", show_header=True, header_style="bold magenta")
    table.add_column("Length (bp/nt)", style="green")
    table.add_column("Scaffold Count", style="green")
    table.add_column("GC Content", style="green")
    table.add_column("N-50", style="green")
    table.add_column("L-50", style="green")
    table.add_column("%N", style="green")
    
    ## Table Population and Formating
    try:
        seq_length, seq_scaffolds, seq_gc, seq_n50, seq_l50, seq_n = ReturnFileStats(filePath)
        table.add_row(str(seq_length), seq_scaffolds, str(seq_gc), str(seq_n50), str(seq_l50), str(seq_n)) 
                
    except Exception as e:
        console.print(f"[bold red]FATAL PARSING ERROR:[/bold red] {e}")
        return

    console.print("\n")
    console.rule(f"[bold cyan]Analyzing ({file_name})[/bold cyan]")
    console.print(table)

def DisplayHelpMenu():
    console.rule("[bold cyan]FASTA File Analyzer Tool[/bold cyan]")
    
    console.print("A tool for quick genomic data summaries.", justify="center", style="italic yellow")
    console.print("\n")

    usage_text = "python <sequence-analyzer> <path/to/file.fasta>"
    console.print(
        Panel(
            usage_text, 
            title="[bold green]Usage[/bold green]", 
            border_style="green", 
        ),
        justify="center"
    )
    console.print("\n")

    console.print("[bold magenta]Options:[/bold magenta]")
    console.print("* [cyan]<path/to/file.fasta>[/cyan]: The required path to your FASTA, FA, FNA, or FAS file.")
    console.print("* [cyan]-h / --help[/cyan]: Display this help menu.") 
    console.print("[bold blue]Note:[/bold blue]")
    console.print("* [cyan]Paths:[/cyan] Paths can be either absolute or relative.")
    console.print("\n")

    console.rule("[dim]Thank you for using the Analyzer![/dim]")

## Argument Checking
if (len(sys.argv) < 2):
    error_message = Text("Error: ", style="bold red")
    error_message.append("No file path provided")
    console.print(error_message)

    console.print("[bold yellow]Usage:[/bold yellow] python sequence-analyzer.py <fasta_file_path>")
    console.print("[bold yellow]Help:[/bold yellow] for help use --h or --help")
    sys.exit(1)

if (len(sys.argv) >= 2):
    for path_idx in range(len(sys.argv)-1):
        arg = sys.argv[path_idx+1]
        if arg == "--h" or arg == "--help":
            DisplayHelpMenu()
            continue
        if (FileExistsAndIsFasta(arg)):
            console.print(f"[bold green]Analyzing file:[/bold green] [italic blue] {arg} [/italic blue]")
            DisplayFileStats(arg)
