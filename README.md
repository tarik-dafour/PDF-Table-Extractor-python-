# PDF Table Extractor

A Python script that extracts tables from PDF files using the `camelot-py` library. This tool provides comprehensive table extraction capabilities with support for multiple output formats and detailed extraction statistics.

## Features

- **Multiple Extraction Flavors**: Support for both 'lattice' (tables with borders) and 'stream' (tables without borders) extraction methods
- **Flexible Page Selection**: Extract tables from all pages, specific pages, or page ranges
- **Multiple Output Formats**: Save tables as CSV files or Excel spreadsheets
- **Detailed Statistics**: Get accuracy, whitespace percentage, and parsing reports for each table
- **Command Line Interface**: Easy-to-use CLI with various options
- **Error Handling**: Comprehensive error handling and validation

## Installation

### Prerequisites

- Python 3.7 or higher
- pip package manager

### Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install camelot-py[cv]
pip install pandas
pip install opencv-python
pip install openpyxl
```

### System Dependencies (for camelot-py)

On Windows:
- No additional dependencies required

On macOS:
```bash
brew install ghostscript tcl-tk
```

On Ubuntu/Debian:
```bash
sudo apt-get install ghostscript python3-tk
```

## Usage

### Basic Usage

```bash
python pdf_table_extractor.py your_file.pdf
```

### Advanced Usage

```bash
# Extract tables from specific pages
python pdf_table_extractor.py your_file.pdf --pages "1,3,5"

# Use stream flavor for tables without borders
python pdf_table_extractor.py your_file.pdf --flavor stream

# Save to Excel file
python pdf_table_extractor.py your_file.pdf --excel

# Display table summary
python pdf_table_extractor.py your_file.pdf --summary

# Display specific table in console
python pdf_table_extractor.py your_file.pdf --display 0

# Custom output directory
python pdf_table_extractor.py your_file.pdf --output-dir my_tables
```

### Command Line Options

| Option | Description | Default |
|--------|-------------|---------|
| `pdf_file` | Path to the PDF file | Required |
| `--pages` | Pages to extract ('all', 'first', 'last', or '1,3,5') | 'all' |
| `--flavor` | Extraction flavor ('lattice' or 'stream') | 'lattice' |
| `--output-dir` | Directory to save CSV files | 'extracted_tables' |
| `--excel` | Save tables to Excel file | False |
| `--display` | Display table at specified index | 0 |
| `--summary` | Print table extraction summary | False |

## Extraction Flavors

### Lattice (Default)
- Best for tables with clear borders/lines
- More accurate for structured tables
- Slower processing time

### Stream
- Best for tables without borders
- Good for text-based tables
- Faster processing time

## Output Formats

### CSV Files
- Each table saved as a separate CSV file
- Files named: `{pdf_name}_table_{number}_page_{page}.csv`
- Saved in the specified output directory

### Excel File
- All tables saved in a single Excel file
- Each table on a separate worksheet
- File named: `{pdf_name}_tables.xlsx`

## Example Output

```
Extracting tables from sample.pdf...
Using flavor: lattice
Pages: all
Successfully extracted 3 tables

============================================================
TABLE EXTRACTION SUMMARY
============================================================
PDF File: sample.pdf
Total Tables Extracted: 3
Extraction Flavor: lattice
Pages Processed: all
------------------------------------------------------------
Table 1:
  - Page: 1
  - Order: 1
  - Shape: 10 rows × 5 columns
  - Accuracy: 95.20%
  - Whitespace: 2.10%

Saved table 1 to: extracted_tables/sample_table_1_page_1.csv
Saved table 2 to: extracted_tables/sample_table_2_page_1.csv
Saved table 3 to: extracted_tables/sample_table_3_page_2.csv

Saved 3 CSV files to 'extracted_tables' directory
Excel file saved: sample_tables.xlsx

Extraction completed successfully!
```

## Using as a Python Module

You can also use the `PDFTableExtractor` class in your own Python scripts:

```python
from pdf_table_extractor import PDFTableExtractor

# Initialize extractor
extractor = PDFTableExtractor("your_file.pdf")

# Extract tables
tables = extractor.extract_tables(pages="all", flavor="lattice")

# Get table information
table_info = extractor.get_table_info()

# Save to CSV
csv_files = extractor.save_tables_to_csv("output_dir")

# Save to Excel
excel_file = extractor.save_tables_to_excel()

# Print summary
extractor.print_table_summary()

# Display specific table
extractor.display_table(table_index=0, max_rows=10)
```

## Troubleshooting

### Common Issues

1. **"No tables found"**
   - Try different extraction flavors (lattice vs stream)
   - Check if the PDF actually contains tables
   - Verify the PDF is not corrupted

2. **Low accuracy scores**
   - Tables with complex formatting may have lower accuracy
   - Try adjusting the extraction parameters
   - Consider manual verification for critical data

3. **Installation errors**
   - Ensure you have the correct Python version
   - Install system dependencies for your OS
   - Use virtual environments to avoid conflicts

### Performance Tips

- Use 'stream' flavor for faster processing of large PDFs
- Extract specific pages instead of 'all' for large documents
- Process tables in batches for very large files

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve this tool.
