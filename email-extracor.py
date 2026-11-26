import os
import re

input_file = "notes.txt"
output_file = "extracted_emails.txt"

# Create a sample text file if it does not exist yet
if not os.path.exists(input_file):
    sample_data = (
        "Team contacts:\n"
        "HR: hr@codealpha.tech\n"
        "Support: support@codealpha.tech, services.codealpha@gmail.com\n"
        "Repeated address: hr@codealpha.tech\n"
    )
    with open(input_file, "w", encoding="utf-8") as f:
        f.write(sample_data)
    print(f"Created sample '{input_file}' for testing.")

# Read the text file
with open(input_file, "r", encoding="utf-8") as f:
    text = f.read()

# Find email addresses and remove duplicates
pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
matches = re.findall(pattern, text)
unique_emails = list(dict.fromkeys(matches))

# Save extracted emails to output file
with open(output_file, "w", encoding="utf-8") as f:
    for email in unique_emails:
        f.write(email + "\n")

print(f"Found {len(unique_emails)} unique email(s):")
for email in unique_emails:
    print(" -", email)
print(f"Saved to '{output_file}'.")