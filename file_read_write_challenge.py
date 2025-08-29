def modify_and_write_file(input_filename, output_filename):
    try:
        # Open and read the input file
        with open(input_filename, 'r') as file:
            content = file.read()
        
        # Modify content (e.g., convert to uppercase)
        modified_content = content.upper()
        
        # Write to new file
        with open(output_filename, 'w') as file:
            file.write(modified_content)
        print(f"Successfully modified and saved to {output_filename}")
    
    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' was not found.")
    except PermissionError:
        print(f"Error: Permission denied to read '{input_filename}' or write to '{output_filename}'.")
    except IOError:
        print("Error: An I/O error occurred while reading or writing the file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Get filename from user
input_filename = input("Enter the input filename: ")
output_filename = input("Enter the output filename: ")

# Process the files
modify_and_write_file(input_filename, output_filename)