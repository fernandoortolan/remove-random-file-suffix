def read_file_to_list(filename: str) -> list[str]:
    """
    Read a text file and return its contents as a list of strings.

    Each line in the file is converted into an element of the returned list.
    The newline character at the end of each line is removed.

    Args:
        filename (str): Path to the text file to be read.

    Returns:
        list: A list containing each file line as a string.

    Raises:
        FileNotFoundError: If the specified file does not exist.
    """
    lines = []

    try:
        with open(filename, "r") as file:
            for line in file:
                cleaned_line = line.rstrip("\n")
                lines.append(cleaned_line)
    except FileNotFoundError as e:
        raise FileNotFoundError(f"File '{filename}' not found") from e

    return lines
