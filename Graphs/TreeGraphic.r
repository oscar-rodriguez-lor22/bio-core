if (!require("ape")) install.packages("ape")
library(optparse)
library(ape)

option_list <- list(
		    make_option(c("-i", "--input"), type="character", default=NULL, help="Path to the directory with the .nwk or .nex files", action=""),
		    make_option(c("-o", "--output"), type="character", default=NULL, help="Output path"),
		    make_option(c("-e", "--extension"), type="character", default=NULL, help="The extension type of the files, options are .nwk or .nex"),
		    make_option(c("-t", "--type"), type="character", default=NULL, help="Specifies the type of graph to be created. Options are phylogram, cladogram, fan (circular), or unrooted"),
		    make_option(c("-v", "--verbose"), type="logical", default=FALSE, help="Print file names as they are being processed?"),
		    make_option(c("-f", "--force"), type="logical", default="FALSE", help="Overwrite the output file if it already exists?"),
)

opt_parser <- OptionParser(option_list=option_list)
opt <- parse_args(opt_parser)
