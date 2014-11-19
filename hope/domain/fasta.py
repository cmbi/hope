def parse_sequence(fasta):
    """
    Parses the sequence from fasta formatted text.

    :param fasta: the fasta formatted text
    """
    return ''.join([l for l in fasta.splitlines() if not l.startswith('>')])
