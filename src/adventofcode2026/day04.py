from typing import Any


def sequence_length_possible(barcode: str, seqlen: int) -> bool:
    for start in range(seqlen):
        required = "?"
        for c in barcode[start::seqlen]:
            if c == "?":
                continue
            if c == required:
                continue
            if required == "?":
                required = c
                continue
            return False
    return True


def shortest_sequence(barcode: str) -> int:
    for seqlen in range(1, len(barcode)):
        if sequence_length_possible(barcode, seqlen):
            return seqlen
    return len(barcode)


def run(text: str) -> tuple[Any, Any]:
    total_separate = 0
    for barcode in text.splitlines():
        total_separate += shortest_sequence(barcode)

    combined_barcode = text.replace("\n", "")
    total_combined = shortest_sequence(combined_barcode)

    return total_separate, total_combined
