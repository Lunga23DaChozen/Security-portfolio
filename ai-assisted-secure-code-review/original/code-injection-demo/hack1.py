
# Define main entry point
#   - Open hack1.txt in read mode
#   - Read contents of the file

# Prepare execution environment
#   - Store file contents in a variable
#   - Ensure the contents are treated as Python code

# Execute injected code
#   - Use exec() to run the file contents
#   - This allows hack() function call to be injected via input

# Handle errors defensively
#   - Wrap exec() in try/except
#   - Print error message if execution fails

# End program gracefully
#   - Close file automatically using with-statement
#   - Confirm completion with a status message

"""
Reads and executes Python code injected via hack1.txt.
Intended for practical demonstration of code injection.
"""

def hack():
    print("Hack function executed!")

def main():
    try:
        with open('hack1.txt', 'r') as file:
            code = file.read()
            if code.strip():
                exec(code)
            else:
                print("hack1.txt is empty — nothing to execute.")
    except Exception as e:
        print(f"An error occurred: {e}")
    else:
        print("Code executed successfully.")

if __name__ == "__main__":
    main()
