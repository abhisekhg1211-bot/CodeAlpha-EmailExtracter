import re
import os

def extract_emails(input_file, output_file):
    if not os.path.exists(input_file):
        print(f"Error: '{input_file}' not found.")
        return

    with open(input_file, "r", encoding="utf-8") as file:
        content = file.read()

    # Regex pattern to match email addresses
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    emails = re.findall(email_pattern, content)

    # Remove duplicates while preserving order
    unique_emails = list(dict.fromkeys(emails))

    with open(output_file, "w", encoding="utf-8") as file:
        for email in unique_emails:
            file.write(email + "\n")

    print(f"Extracted {len(unique_emails)} unique email(s) and saved them to '{output_file}'.")

if __name__ == "__main__":
    sample_input = "sample_input.txt"
    output_file = "extracted_emails.txt"

    # Creates a sample input file automatically if one doesn't exist
    if not os.path.exists(sample_input):
        with open(sample_input, "w", encoding="utf-8") as f:
            f.write(
                "Contact support at support@example.com or hr@company.org.\n"
                "Backup: admin.user123@domain.co.in\n"
                "Duplicate check: support@example.com\n"
            )
        print(f"Created '{sample_input}' for testing.")

    extract_emails(sample_input, output_file)