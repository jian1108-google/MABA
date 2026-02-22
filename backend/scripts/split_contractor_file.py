#!/usr/bin/env python3
"""
Split All_contractor.txt into two files of approximately 70MB each.
"""

import os
from pathlib import Path

def split_file(input_file, output_file1, output_file2, split_size_mb=70):
    """
    Split a file into two parts at approximately the specified size.
    
    Args:
        input_file: Path to input file
        output_file1: Path to first output file
        output_file2: Path to second output file
        split_size_mb: Size in MB for the first file
    """
    split_size_bytes = split_size_mb * 1024 * 1024  # Convert MB to bytes
    
    input_path = Path(input_file)
    output_path1 = Path(output_file1)
    output_path2 = Path(output_file2)
    
    # Read header line
    with open(input_path, 'r', encoding='utf-8') as f:
        header = f.readline()
    
    print(f"Header: {header[:100]}...")
    print(f"Input file size: {input_path.stat().st_size / (1024*1024):.2f} MB")
    print(f"Target size for first file: {split_size_mb} MB ({split_size_bytes:,} bytes)")
    
    with open(input_path, 'r', encoding='utf-8') as infile:
        with open(output_path1, 'w', encoding='utf-8') as outfile1:
            with open(output_path2, 'w', encoding='utf-8') as outfile2:
                # Write header to both files
                outfile1.write(header)
                outfile2.write(header)
                
                current_size = len(header.encode('utf-8'))
                file1_done = False
                line_count1 = 1  # Header already written
                line_count2 = 1  # Header already written
                
                for line in infile:
                    line_bytes = len(line.encode('utf-8'))
                    
                    if not file1_done:
                        # Check if adding this line would exceed the target size
                        if current_size + line_bytes > split_size_bytes:
                            # Find a good break point - try to break at a complete line
                            file1_done = True
                            print(f"\nSwitching to file 2 at line {line_count1}")
                            print(f"File 1 size: {current_size / (1024*1024):.2f} MB")
                            outfile2.write(line)
                            line_count2 += 1
                        else:
                            outfile1.write(line)
                            current_size += line_bytes
                            line_count1 += 1
                    else:
                        outfile2.write(line)
                        line_count2 += 1
    
    # Report final sizes
    size1 = output_path1.stat().st_size / (1024*1024)
    size2 = output_path2.stat().st_size / (1024*1024)
    
    print(f"\nSplit complete!")
    print(f"File 1: {output_path1.name}")
    print(f"  Size: {size1:.2f} MB")
    print(f"  Lines: {line_count1:,}")
    print(f"\nFile 2: {output_path2.name}")
    print(f"  Size: {size2:.2f} MB")
    print(f"  Lines: {line_count2:,}")
    print(f"\nTotal: {size1 + size2:.2f} MB, {line_count1 + line_count2 - 2:,} data lines (excluding headers)")

if __name__ == "__main__":
    # Set up paths
    base_dir = Path(__file__).parent.parent.parent
    input_file = base_dir / "contractors" / "All_contractor.txt"
    output_file1 = base_dir / "contractors" / "All_contractor_part1.txt"
    output_file2 = base_dir / "contractors" / "All_contractor_part2.txt"
    
    split_file(input_file, output_file1, output_file2, split_size_mb=70)

