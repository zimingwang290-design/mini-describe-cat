"""Writes one line describing a cat."""

import os

ENTRY_TEXT = "A tubby calico who exclusively kneads the exact spot on your bladder at 4:13 a.m. while maintaining direct eye contact."

def main():
    text = ENTRY_TEXT
    
    # Assertions
    assert isinstance(text, str), "Text must be a string"
    assert 1 <= len(text) <= 200, "Text must be between 1 and 200 characters"
    assert text.strip() != "", "Text must not be blank"
    assert "\n" not in text, "Text must not contain a newline"
    assert "\r" not in text, "Text must not contain a carriage return"
    
    # Get output directory
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    
    # Create directory if needed
    os.makedirs(output_dir, exist_ok=True)
    
    # Define file path
    file_path = os.path.join(output_dir, "entry.txt")
    
    # Write file as UTF-8 with no trailing newline
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(text)
        
    # Set permissions to 0o644
    os.chmod(file_path, 0o644)
    
    # Print character count
    print(len(text))

if __name__ == "__main__":
    main()
