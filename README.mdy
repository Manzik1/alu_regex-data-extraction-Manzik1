Regex Data Extraction & Secure Validation
Project Overview

This project demonstrates a regex-based data extraction system designed to process large volumes of raw text returned from an external API. The program extracts structured data while applying validation and security-aware handling to prevent unsafe or malformed input from being treated as valid.

The solution focuses on accuracy, real-world data formats, and defensive programming, as expected of a Junior Frontend Developer.

Features

The program extracts and processes the following data types:

Email addresses

URLs

Phone numbers

Credit card numbers

Each data type is:

Extracted using regular expressions

Validated to reject malformed or suspicious input

Masked where necessary to protect sensitive information

Project Structure

alu_regex-data-extraction-manzikevin/
│
├── src/
│   └── main.py
│
├── sample_input.txt
├── sample_output.json
└── README.md

How It Works
1. Input Handling

Raw text is read from a predefined text file (sample_input.txt).
The input is designed to resemble real-world API data, including mixed formatting and spacing.

def read_input(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()

2. Data Extraction & Validation

All extraction logic is handled inside the extract_data() function.

Email Addresses

Extracted using regex

Rejected if they contain invalid patterns (e.g. double dots or invalid TLDs)

Masked to avoid exposing full email addresses

Example output:

j***@example.com

URLs

Only http and https URLs are accepted to prevent scheme abuse

Suspicious patterns are ignored

Only the protocol and domain are retained, hiding paths and queries

Example output:

https://example.com/***


Phone Numbers

Supports common real-world formats such as:

(123) 456-7890

123-456-7890

123.456.7890

Non-digit characters are removed before masking

Middle digits are hidden for privacy

Example output:

123***7890


Credit Card Numbers

Supports space, dash, and dot-separated formats

Validates that the number contains exactly 16 digits

Masks all digits except the last four

Example output:

**** **** **** 3456

Security Considerations

This project demonstrates security awareness by:

Rejecting malformed or suspicious input

Preventing URL scheme injection (e.g. javascript:)

Masking sensitive personal and financial data

Avoiding unnecessary exposure of raw extracted values

The goal is not to implement full backend security, but to show defensive thinking when handling untrusted input.

Output

Extracted and sanitized data is written to sample_output.json in a structured and readable format.

{
    "emails": [],
    "urls": [],
    "phones": [],
    "credit_cards": []
}


How to Run

From the project root directory:

python3 main.py



After execution:

sample_output.json will be generated or updated

A confirmation message will be printed to the console

Notes

All regex patterns and validation logic were written manually.

AI tools were only used to generate realistic sample input text for testing, in accordance with the assignment rules.

No UI or frontend interface is required for this project.

Author

Manzi Kevin
