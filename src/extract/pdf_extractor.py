import fitz
import os
import re

def clean_text(text):
    text = re.sub(r'\b[\w\.-]+@[\w\.-]+\.\w+\b', '', text)
    text = re.sub(r'\b(?:\d{1,2}[-/]\d{1,2}[-/]\d{2,4}|\w{3,9}\s\d{1,2},\s?\d{4}|\d{4}[-/]\d{1,2}[-/]\d{1,2})\b', '', text)
    text = re.sub(r'\$?\d+(?:\.\d+)?', '', text)
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def extract_invoice_id(text):
    patterns = [
        r'(?i)invoice\s*(?:id|no|number|#|num|n)\s*[:\-]?\s*([A-Z0-9\-\/]+)',
        r'(?i)\bINV[-/ ]?\d+\b',
        r'(?i)\bInvoice\s*[:\-]?\s*([A-Z0-9\-\/]+)',
        r'(?i)\bBill\s*(?:No|Number|#)\s*[:\-]?\s*([A-Z0-9\-\/]+)',
    ]
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return match.group(1).strip()
    return "Invoice ID not found."

def extract_text_from_pdf(pdf_path):
    if not os.path.exists(pdf_path):
        return None, None
    try:
        doc = fitz.open(pdf_path)
        full_text = ""
        for page in doc:
            full_text += page.get_text("text") + "\n"
        doc.close()
        invoice_id = extract_invoice_id(full_text)
        cleaned_text = clean_text(full_text)
        return cleaned_text, invoice_id
    except Exception as e:
        return None, None
