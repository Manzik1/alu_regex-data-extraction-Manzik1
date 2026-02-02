#!/usr/bin/env python3
import re
import json

def read_input(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()

def extract_data(text):
    results = {
        "emails": [],
        "urls": [],
        "phones": [],
        "credit_cards": []
    }

    # ---------- EMAILS ----------
    emails = re.findall(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+',text)

    for email in emails:
        if ".." in email:
            continue
        if len(email.split(".")[-1]) < 2:
            continue

        name, domain = email.split("@")
        results["emails"].append(name[0] + "***@" + domain)

    # ---------- URLS ----------
    urls = re.findall(r'https?://[^\s<>"]+|www\.[^\s<>"]+',text)

    for url in urls:
        # Only http and https URLs are allowed to prevent scheme abuse
        if not url.startswith(("http://", "https://")):
            continue
        if ".." in url:
            continue

        protocol, rest = url.split("://", 1)
        domain = rest.split("/", 1)[0]
        results["urls"].append(protocol + "://" + domain + "/***")

    # ---------- PHONES ----------
    phones = re.findall(r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',text)

    for phone in phones:
        digits = re.sub(r'\D', '', phone)
        results["phones"].append(digits[:3] + "***" + digits[-4:])

    # ---------- CREDIT CARDS ----------
    cards = re.findall(r'\b\d{4}[-.\s]?\d{4}[-.\s]?\d{4}[-.\s]?\d{4}\b',text)

    for card in cards:
        clean = re.sub(r'\D', '', card)
        if len(clean) != 16:
            continue

        results["credit_cards"].append("**** **** **** " + clean[-4:])

    return results

def main():
    text = read_input("sample_input.txt")
    extracted = extract_data(text)

    with open("sample_output.json", "w", encoding="utf-8") as f:
        json.dump(extracted, f, indent=4)

    print("Extraction completed successfully.")

if __name__ == "__main__":
    main()

