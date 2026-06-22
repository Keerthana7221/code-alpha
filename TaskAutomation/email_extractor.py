"""Email Address Extractor

Reads an input text file, extracts all valid email addresses using a regular
expression, removes duplicates, saves results to an output text file, and
prints extraction statistics.
"""

from pathlib import Path
import re
import sys

# Regular expression pattern for matching typical email addresses.
EMAIL_PATTERN = re.compile(
    r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b"
)


def load_text_file(file_path: Path) -> str:
    """Load text content from a file.

    Raises FileNotFoundError if the file does not exist or is not readable.
    """
    if not file_path.exists():
        raise FileNotFoundError(f"Input file not found: {file_path}")
    if not file_path.is_file():
        raise FileNotFoundError(f"Input path is not a file: {file_path}")

    try:
        return file_path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        # Attempt fallback encoding for files with legacy encodings.
        return file_path.read_text(encoding="latin-1")


def extract_emails(text: str) -> list[str]:
    """Extract unique email addresses from text while preserving order."""
    raw_matches = EMAIL_PATTERN.findall(text)
    unique_emails = []
    lower_seen = set()

    for email in raw_matches:
        normalized = email.lower()
        if normalized not in lower_seen:
            unique_emails.append(email)
            lower_seen.add(normalized)

    return unique_emails


def save_emails(emails: list[str], output_path: Path) -> None:
    """Write extracted email addresses to the specified output file."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_text = "\n".join(emails) + ("\n" if emails else "")
    output_path.write_text(output_text, encoding="utf-8")


def display_stats(input_path: Path, output_path: Path, emails: list[str], original_count: int) -> None:
    """Print extraction summary statistics for the user."""
    print("\nEmail Address Extraction Summary")
    print("---------------------------------")
    print(f"Input file:          {input_path}")
    print(f"Output file:         {output_path}")
    print(f"Total email matches: {original_count}")
    print(f"Unique emails saved: {len(emails)}")
    print(f"Output file saved:   {output_path.exists()}")

    if len(emails) == 0:
        print("Warning: No valid email addresses were found in the input file.")


def main() -> int:
    """Main entry point for the Email Address Extractor CLI."""
    if len(sys.argv) not in (2, 3):
        print("Usage: python email_extractor.py <input_file> [output_file]")
        print("Example: python email_extractor.py data/sample_input.txt data/sample_output.txt")
        return 1

    input_file = Path(sys.argv[1])
    output_file = Path(sys.argv[2]) if len(sys.argv) == 3 else Path("extracted_emails.txt")

    try:
        content = load_text_file(input_file)
    except FileNotFoundError as error:
        print(f"Error: {error}")
        return 1
    except Exception as error:
        print(f"Error reading file: {error}")
        return 1

    if not content.strip():
        print(f"Error: Input file '{input_file}' appears to be empty or contain only whitespace.")
        save_emails([], output_file)
        return 1

    emails = extract_emails(content)
    save_emails(emails, output_file)
    display_stats(input_file, output_file, emails, original_count=len(EMAIL_PATTERN.findall(content)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
