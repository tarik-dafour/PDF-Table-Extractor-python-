#!/usr/bin/env python3
"""
Example usage of the PDF Table Extractor

This script demonstrates how to use the PDFTableExtractor class
programmatically with various options and configurations.
"""

from pdf_table_extractor import PDFTableExtractor
import os


def example_basic_extraction():
    """Example of basic table extraction."""
    print("=== Basic Table Extraction Example ===")
    
    # Replace with your PDF file path
    pdf_file = "sample.pdf"
    
    if not os.path.exists(pdf_file):
        print(f"PDF file '{pdf_file}' not found. Please provide a valid PDF file.")
        return
    
    try:
        # Initialize extractor
        extractor = PDFTableExtractor(pdf_file)
        
        # Extract tables using default settings (lattice flavor, all pages)
        tables = extractor.extract_tables()
        
        if len(tables) == 0:
            print("No tables found in the PDF.")
            return
        
        # Print summary
        extractor.print_table_summary()
        
        # Save to CSV
        csv_files = extractor.save_tables_to_csv("output_csv")
        print(f"Saved {len(csv_files)} CSV files")
        
    except Exception as e:
        print(f"Error: {str(e)}")


def example_stream_extraction():
    """Example of stream-based table extraction."""
    print("\n=== Stream Extraction Example ===")
    
    pdf_file = "sample.pdf"
    
    if not os.path.exists(pdf_file):
        print(f"PDF file '{pdf_file}' not found. Please provide a valid PDF file.")
        return
    
    try:
        extractor = PDFTableExtractor(pdf_file)
        
        # Extract tables using stream flavor (better for tables without borders)
        tables = extractor.extract_tables(flavor="stream")
        
        if len(tables) == 0:
            print("No tables found in the PDF.")
            return
        
        # Get detailed table information
        table_info = extractor.get_table_info()
        
        print("Table Information:")
        for info in table_info:
            print(f"  Table {info['table_index'] + 1}:")
            print(f"    Page: {info['page']}")
            print(f"    Shape: {info['shape']}")
            print(f"    Accuracy: {info['accuracy']:.2f}%")
            print(f"    Whitespace: {info['whitespace']:.2f}%")
        
        # Save to Excel
        excel_file = extractor.save_tables_to_excel("stream_tables.xlsx")
        print(f"Saved to Excel: {excel_file}")
        
    except Exception as e:
        print(f"Error: {str(e)}")


def example_specific_pages():
    """Example of extracting tables from specific pages."""
    print("\n=== Specific Pages Extraction Example ===")
    
    pdf_file = "sample.pdf"
    
    if not os.path.exists(pdf_file):
        print(f"PDF file '{pdf_file}' not found. Please provide a valid PDF file.")
        return
    
    try:
        extractor = PDFTableExtractor(pdf_file)
        
        # Extract tables from specific pages (e.g., pages 1 and 3)
        tables = extractor.extract_tables(pages="1,3", flavor="lattice")
        
        if len(tables) == 0:
            print("No tables found in the specified pages.")
            return
        
        print(f"Extracted {len(tables)} tables from pages 1 and 3")
        
        # Display first table
        extractor.display_table(table_index=0, max_rows=5)
        
        # Save to custom directory
        csv_files = extractor.save_tables_to_csv("specific_pages_output")
        print(f"Saved {len(csv_files)} CSV files")
        
    except Exception as e:
        print(f"Error: {str(e)}")


def example_table_analysis():
    """Example of analyzing extracted tables."""
    print("\n=== Table Analysis Example ===")
    
    pdf_file = "sample.pdf"
    
    if not os.path.exists(pdf_file):
        print(f"PDF file '{pdf_file}' not found. Please provide a valid PDF file.")
        return
    
    try:
        extractor = PDFTableExtractor(pdf_file)
        tables = extractor.extract_tables()
        
        if len(tables) == 0:
            print("No tables found in the PDF.")
            return
        
        # Analyze each table
        for i, table in enumerate(tables):
            print(f"\nTable {i + 1} Analysis:")
            print(f"  DataFrame shape: {table.df.shape}")
            print(f"  Column names: {list(table.df.columns)}")
            print(f"  First few rows:")
            print(table.df.head(3).to_string(index=False))
            print(f"  Accuracy: {table.accuracy:.2f}%")
            
            # Check for empty cells
            empty_cells = table.df.isnull().sum().sum()
            total_cells = table.df.shape[0] * table.df.shape[1]
            print(f"  Empty cells: {empty_cells}/{total_cells} ({empty_cells/total_cells*100:.1f}%)")
        
    except Exception as e:
        print(f"Error: {str(e)}")


def main():
    """Run all examples."""
    print("PDF Table Extractor - Example Usage")
    print("=" * 50)
    
    # Check if sample PDF exists
    pdf_file = "sample.pdf"
    if not os.path.exists(pdf_file):
        print(f"Note: '{pdf_file}' not found. Please place a PDF file named 'sample.pdf' in the current directory")
        print("or modify the examples to use your PDF file path.")
        print("\nYou can also run the script from command line:")
        print("python pdf_table_extractor.py your_file.pdf --summary")
        return
    
    # Run examples
    example_basic_extraction()
    example_stream_extraction()
    example_specific_pages()
    example_table_analysis()
    
    print("\n" + "=" * 50)
    print("Examples completed!")


if __name__ == "__main__":
    main()
