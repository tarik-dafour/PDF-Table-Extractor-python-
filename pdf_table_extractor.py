#!/usr/bin/env python3
"""
PDF Table Extractor using camelot-py

This script extracts tables from PDF files using the camelot-py library.
It supports various output formats and provides detailed information about extracted tables.

Requirements:
    pip install camelot-py[cv]
    pip install pandas
    pip install opencv-python
"""

import camelot
import pandas as pd
import os
import sys
from pathlib import Path
import argparse
from typing import List, Dict, Any


class PDFTableExtractor:
    """A class to extract tables from PDF files using camelot-py."""
    
    def __init__(self, pdf_path: str):
        """
        Initialize the PDF Table Extractor.
        
        Args:
            pdf_path (str): Path to the PDF file
        """
        self.pdf_path = Path(pdf_path)
        if not self.pdf_path.exists():
            raise FileNotFoundError(f"PDF file not found: {pdf_path}")
        
        self.tables = None
        self.extraction_stats = {}
    
    def extract_tables(self, pages: str = 'all', flavor: str = 'lattice') -> List[camelot.Table]:
        """
        Extract tables from the PDF file.
        
        Args:
            pages (str): Pages to extract from. Can be 'all', 'first', 'last', or page numbers like '1,3,5'
            flavor (str): Table extraction flavor ('lattice' or 'stream')
        
        Returns:
            List[camelot.Table]: List of extracted tables
        """
        try:
            print(f"Extracting tables from {self.pdf_path.name}...")
            print(f"Using flavor: {flavor}")
            print(f"Pages: {pages}")
            
            # Extract tables using camelot
            self.tables = camelot.read_pdf(
                str(self.pdf_path),
                pages=pages,
                flavor=flavor
            )
            
            # Store extraction statistics
            self.extraction_stats = {
                'total_tables': len(self.tables),
                'flavor': flavor,
                'pages': pages,
                'file_name': self.pdf_path.name
            }
            
            print(f"Successfully extracted {len(self.tables)} tables")
            return self.tables
            
        except Exception as e:
            print(f"Error extracting tables: {str(e)}")
            raise
    
    def get_table_info(self) -> List[Dict[str, Any]]:
        """
        Get information about extracted tables.
        
        Returns:
            List[Dict]: List of dictionaries containing table information
        """
        if self.tables is None:
            raise ValueError("No tables extracted. Call extract_tables() first.")
        
        table_info = []
        for i, table in enumerate(self.tables):
            info = {
                'table_index': i,
                'page': table.page,
                'order': table.order,
                'shape': table.df.shape,
                'accuracy': table.accuracy,
                'whitespace': table.whitespace,
                'parsing_report': table.parsing_report
            }
            table_info.append(info)
        
        return table_info
    
    def save_tables_to_csv(self, output_dir: str = "extracted_tables") -> List[str]:
        """
        Save extracted tables to CSV files.
        
        Args:
            output_dir (str): Directory to save CSV files
            
        Returns:
            List[str]: List of saved file paths
        """
        if self.tables is None:
            raise ValueError("No tables extracted. Call extract_tables() first.")
        
        # Create output directory
        output_path = Path(output_dir)
        output_path.mkdir(exist_ok=True)
        
        saved_files = []
        base_name = self.pdf_path.stem
        
        for i, table in enumerate(self.tables):
            # Create filename
            filename = f"{base_name}_table_{i+1}_page_{table.page}.csv"
            filepath = output_path / filename
            
            # Save table to CSV
            table.df.to_csv(filepath, index=False, header=True)
            saved_files.append(str(filepath))
            print(f"Saved table {i+1} to: {filepath}")
        
        return saved_files
    
    def save_tables_to_excel(self, output_file: str = None) -> str:
        """
        Save all extracted tables to a single Excel file with multiple sheets.
        
        Args:
            output_file (str): Output Excel file path. If None, uses PDF name with .xlsx extension
            
        Returns:
            str: Path to the saved Excel file
        """
        if self.tables is None:
            raise ValueError("No tables extracted. Call extract_tables() first.")
        
        if output_file is None:
            output_file = f"{self.pdf_path.stem}_tables.xlsx"
        
        with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
            for i, table in enumerate(self.tables):
                sheet_name = f"Table_{i+1}_Page_{table.page}"
                # Excel sheet names have a 31 character limit
                if len(sheet_name) > 31:
                    sheet_name = f"T{i+1}_P{table.page}"
                
                table.df.to_excel(writer, sheet_name=sheet_name, index=False)
        
        print(f"Saved all tables to Excel file: {output_file}")
        return output_file
    
    def print_table_summary(self):
        """Print a summary of extracted tables."""
        if self.tables is None:
            print("No tables extracted.")
            return
        
        print("\n" + "="*60)
        print("TABLE EXTRACTION SUMMARY")
        print("="*60)
        print(f"PDF File: {self.extraction_stats['file_name']}")
        print(f"Total Tables Extracted: {self.extraction_stats['total_tables']}")
        print(f"Extraction Flavor: {self.extraction_stats['flavor']}")
        print(f"Pages Processed: {self.extraction_stats['pages']}")
        print("-"*60)
        
        for i, table in enumerate(self.tables):
            print(f"Table {i+1}:")
            print(f"  - Page: {table.page}")
            print(f"  - Order: {table.order}")
            print(f"  - Shape: {table.df.shape[0]} rows × {table.df.shape[1]} columns")
            print(f"  - Accuracy: {table.accuracy:.2f}%")
            print(f"  - Whitespace: {table.whitespace:.2f}%")
            print()
    
    def display_table(self, table_index: int = 0, max_rows: int = 10):
        """
        Display a specific table in the console.
        
        Args:
            table_index (int): Index of the table to display
            max_rows (int): Maximum number of rows to display
        """
        if self.tables is None or table_index >= len(self.tables):
            print("Invalid table index.")
            return
        
        table = self.tables[table_index]
        print(f"\nTable {table_index + 1} (Page {table.page}):")
        print("-" * 50)
        
        # Display table with limited rows
        display_df = table.df.head(max_rows)
        print(display_df.to_string(index=False))
        
        if len(table.df) > max_rows:
            print(f"\n... and {len(table.df) - max_rows} more rows")


def main():
    """Main function to run the PDF table extractor."""
    parser = argparse.ArgumentParser(description="Extract tables from PDF files using camelot-py")
    parser.add_argument("pdf_file", help="Path to the PDF file")
    parser.add_argument("--pages", default="all", help="Pages to extract (e.g., 'all', 'first', '1,3,5')")
    parser.add_argument("--flavor", choices=["lattice", "stream"], default="lattice", 
                       help="Table extraction flavor")
    parser.add_argument("--output-dir", default="extracted_tables", 
                       help="Directory to save CSV files")
    parser.add_argument("--excel", action="store_true", 
                       help="Save tables to Excel file")
    parser.add_argument("--display", type=int, default=0, 
                       help="Display table at specified index")
    parser.add_argument("--summary", action="store_true", 
                       help="Print table extraction summary")
    
    args = parser.parse_args()
    
    try:
        # Initialize extractor
        extractor = PDFTableExtractor(args.pdf_file)
        
        # Extract tables
        tables = extractor.extract_tables(pages=args.pages, flavor=args.flavor)
        
        if len(tables) == 0:
            print("No tables found in the PDF.")
            return
        
        # Print summary if requested
        if args.summary:
            extractor.print_table_summary()
        
        # Display specific table if requested
        if args.display is not None and args.display < len(tables):
            extractor.display_table(args.display)
        
        # Save to CSV
        csv_files = extractor.save_tables_to_csv(args.output_dir)
        print(f"\nSaved {len(csv_files)} CSV files to '{args.output_dir}' directory")
        
        # Save to Excel if requested
        if args.excel:
            excel_file = extractor.save_tables_to_excel()
            print(f"Excel file saved: {excel_file}")
        
        print(f"\nExtraction completed successfully!")
        
    except Exception as e:
        print(f"Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
