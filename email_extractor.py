
import re

print("================================")
print("       EMAIL ADDRESS EXTRACTOR")
print("================================")

text = input("\nEnter your text:\n")

# Find email addresses using Regular Expression
pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

emails = re.findall(pattern, text)

# Remove duplicate email addresses
emails = list(set(emails))

print("\nExtracted Email Addresses:")

if emails:
    for email in emails:
        print(email)

    print("\nTotal Emails Found:", len(emails))
else:
    print("No email addresses found.")

print("\nThank you for using Email Extractor!")
