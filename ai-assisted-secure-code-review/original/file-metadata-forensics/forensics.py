# Import required modules: os and pprint
# Define a function extract_metadata(file_path)
#     Use os.stat() to gather file metadata
#     Store metadata in a dictionary:
#         - File name
#         - File size
#         - File creation time
#         - File last modified time
#         - File last accessed time
#         - Absolute path
#     Return the dictionary
# In the main block:
#     Prompt user for a file path
#     Call extract_metadata(file_path)
#     Use pprint to display the metadata neatly

import os
from pprint import pprint
from datetime import datetime

def format_time(epoch_time):
    """Convert epoch timestamp to human-readable format."""
    return datetime.fromtimestamp(epoch_time).strftime("%Y-%m-%d %H:%M:%S")

def extract_metadata(file_path):
    """Extract metadata from the given file path using os.stat()."""
    try:
        # Get file statistics
        stats = os.stat(file_path)
        
        # Create a dictionary to hold metadata
        metadata = {
            'File Name': os.path.basename(file_path),
            'File Type': os.path.splitext(file_path)[1],
            'File Size (bytes)': stats.st_size,
            'Creation Time': format_time(stats.st_ctime),
            'Last Modified Time': format_time(stats.st_mtime),
            'Last Accessed Time': format_time(stats.st_atime),
            'Absolute Path': os.path.abspath(file_path)
        }
        
        return metadata
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' does not exist.")
        return None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

if __name__ == "__main__":
    file_path = input("Enter the file path: ")
    metadata = extract_metadata(file_path)
    if metadata:
        pprint(metadata)
