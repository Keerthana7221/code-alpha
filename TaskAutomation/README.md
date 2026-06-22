# Email Address Extractor

## 1. Project Abstract
Email Address Extractor is a Python-based automation project that reads random text from a file, extracts valid email addresses using regular expressions, removes duplicate entries, and writes the cleaned list to a separate output file. The tool also displays extraction statistics and gracefully handles missing files or invalid input.

## 2. Introduction
Data extraction is a common automation task for processing raw text files, logs, and unstructured content. This project demonstrates a modular approach to email extraction by separating file handling, regex matching, deduplication, and reporting into reusable functions.

## 3. Objectives
- Read a text file containing random text
- Extract valid email addresses using regular expressions
- Remove duplicate email addresses
- Save extracted emails to a separate text file
- Display extraction statistics to the user
- Handle missing files and invalid input cleanly
- Use functions and modular code organization
- Add comprehensive comments and documentation

## 4. System Requirements
- Python 3.8 or newer
- No external dependencies required
- Works on Windows, macOS, and Linux

## 5. Algorithm
1. Read input text from a specified file path
2. Validate the file exists and can be opened
3. Apply an email regex pattern to find potential addresses
4. Normalize and deduplicate the matches while preserving order
5. Save unique email addresses to the output file
6. Display summary statistics including counts and file paths
7. Handle missing files, empty content, and decode errors

## 6. Complete Python Source Code
Refer to `email_extractor.py` for the full source code. The main functions are:
- `load_text_file(file_path)`
- `extract_emails(text)`
- `save_emails(emails, output_path)`
- `display_stats(input_path, output_path, emails, original_count)`
- `main()`

## 7. Regex Explanation
The regex used is:
```
\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b
```
- `\b` ensures the match starts and ends on word boundaries
- `[a-zA-Z0-9._%+-]+` matches the local part of the email
- `@` matches the email separator
- `[a-zA-Z0-9.-]+` matches the domain name
- `\.` matches the dot before the top-level domain
- `[a-zA-Z]{2,}` matches a TLD with at least two letters

## 8. Sample Input File
See `data/sample_input.txt` for a sample file containing random text and email addresses.

## 9. Sample Output File
See `data/sample_output.txt` for the extracted email results.

## 10. Time Complexity Analysis
- Reading the file: O(n), where n is the number of characters in the file
- Regex matching: O(n) on average, with scanning through the text
- Deduplication: O(m), where m is the number of matched addresses
- Writing output: O(k), where k is the number of unique emails
Overall complexity: O(n + m + k), which simplifies to O(n) for large inputs.

## 11. Testing Results
Sample execution results:
- Input file processed successfully
- Duplicate emails removed correctly
- Output file contains unique valid addresses only
- Missing file error is handled with a clear message
- Empty or invalid text input is reported cleanly

## 12. Future Scope
- Add support for CSV, PDF, and Word document input files
- Add a graphical user interface or web UI for easier use
- Export extracted emails to Excel or database systems
- Add email validation beyond regex using DNS and MX checks
- Support bulk processing of multiple input files in one run

## 13. Usage
Run the extractor from the command line:
```bash
python email_extractor.py data/sample_input.txt data/sample_output.txt
```
If no output file is provided, the program writes to `extracted_emails.txt`.

## 14. Internship Documentation
See `docs/internship_documentation.md` for internship project documentation and learning details.
