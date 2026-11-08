## Builtin Functions
**list.files()**
**file.exists()**
**cat()**
**stop()**

## optparse (Library)

**make_option()**
args:
    - opt_str: A vector of characters that represents the flags
    - type: The expected data type ("character", "integer", "logical", ect)
    - default: The value used if the flag is missing
    - help: The description for the --help menu
    - action: how to handle the action
**OptionParser()**
args:
    - option_list: A list containg the make_option object.
    - usage: A custom string to go at the top of the help menu.
    - description: A paragraph describing the tools purpose
**parse_args()**
args:
    - object: The OptionParser object
    - args: The raw string from the CLI
    - print_help_and_exit: If TRUE, stops stops the script if --help is found
