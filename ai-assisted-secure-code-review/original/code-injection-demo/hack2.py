# Pseudocode for hack2.py

# Step 1: Define main entry point
#   - Open hack2.txt in read mode
#   - Read contents of the file

# Step 2: Prepare execution environment
#   - Store file contents in a variable
#   - Ensure the contents are treated as Python code

# Step 3: Execute injected code
#   - Use exec() to run the file contents
#   - This allows hack() function call to be injected via input

# Step 4: Handle errors defensively
#   - Wrap exec() in try/except
#   - Print error message if execution fails

# Step 5: End program gracefully
#   - Close file automatically using with-statement
#   - Confirm completion with a status message

def hack():
    print("Hack function executed!")

def main():
    try:
        with open('hack2.txt', 'r') as file:
            code = file.read()
            if code.strip():
                exec(code)
            else:
                print("hack2.txt is empty — nothing to execute.")
    except Exception as e:
        print(f"An error occurred: {e}")
    else:
        print("Code executed successfully.")

if __name__ == "__main__":
    main()
