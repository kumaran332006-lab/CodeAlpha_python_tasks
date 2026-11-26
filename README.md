# CodeAlpha Internship — Task 3: Task Automation (Email Extractor)

A Python automation script built for the **CodeAlpha Python Programming Internship** (`CA/DF1/383642`) to extract unique email addresses from a text file and save them to a clean output file.

## Features
- **Automatic Sample Input:** Creates a sample `notes.txt` file if one does not already exist so it runs immediately.
- **Pattern Matching & Deduplication:** Uses regular expressions (`re`) to find email addresses and removes duplicates while keeping order.
- **Output Export:** Saves all unique email addresses into `extracted_emails.txt`.

## How to Run
```bash
python email_extractor.py