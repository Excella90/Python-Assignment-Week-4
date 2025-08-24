print("Script started")

def read_and_modify_file():
    print("Function started")
    
    filename = input("Enter the name of the file to read: ")
    print(f"You entered: {filename}")
    
    try:
        with open(filename, 'r') as file:
            content = file.read()
            print("File read successfully!")
            
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        return
    except IOError:
        print(f"Error: Could not read the file '{filename}'.")
        return
    
    modified_content = content.upper()
    
    new_filename = "modified_" + filename
    try:
        with open(new_filename, 'w') as new_file:
            new_file.write(modified_content)
            print(f"Modified content written to '{new_filename}'.")
    except IOError:
        print(f"Error: Could not write to file '{new_filename}'.")

read_and_modify_file()
