def read_and_write_file_with_error_handling():
    input_file = input("Please enter the filename to read: ")
    output_file = input("Please enter the filename to write: ")
    
    try:
        with open(input_file, 'r') as file:
            content = file.readlines()
        
        modified_content = [line.strip() + " - modified" for line in content]  # Example modification
        
        with open(output_file, 'w') as file:
            file.writelines(modified_content)
        
        print(f"Successfully written to {output_file}")
    
    except FileNotFoundError:
        print(f"Error: The file {input_file} does not exist.")
    except IOError:
        print(f"Error: Could not read or write to the file.")

read_and_write_file_with_error_handling()
