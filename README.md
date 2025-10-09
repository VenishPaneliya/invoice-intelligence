# 🧠 Smart Invoice Classifier (Python + Machine Learning)

A machine learning–based system that automatically **extracts text from invoices**, processes it using NLP, and **classifies invoices into categories** such as Rent, Utilities, Supplies, etc.  
It provides a REST API for uploading invoices and retrieving classified results, and securely stores all data in a database for analysis.

---

## 📌 Project Overview

This project demonstrates how to build an end-to-end **invoice classification system** using:

- **OCR (Tesseract)** to extract text from PDFs
- **NLP + Machine Learning** to classify text into categories
- **Flask REST API** to expose endpoints for uploading and retrieving invoices
- **MongoDB** to store extracted text and classification results
- **Secure data handling** (temporary storage, masking sensitive fields)

---

## 📂 Project Structure

```
smart-invoice-classifier/
│
├── data/
│   ├── dummy_invoices/          # Generated sample invoices
│   └── labels.csv               # Ground truth labels for training
│
├── src/
│   ├── extract/
│   │   └── pdf_extractor.py     # OCR and text extraction scripts
│   ├── model/
│   │   └── classifier.py        # Training and inference models
│   ├── api/
│   │   └── routes.py            # Flask API endpoints
│   ├── utils/
│   │   └── __init__.py          # Helper functions
│   └── database/
│       └── mongo_db.py          # DB configuration and operations
│
├── tmp_uploads/                 # Temporary storage for uploaded files
├── requirements.txt
├── README.md
└── main.py                      # Main application entry point
```

---

## 🔧 Key Components

### 1. **Data Extraction** (`src/extract/pdf_extractor.py`)
- Uses Tesseract OCR for text extraction from PDF invoices
- Handles various invoice formats and layouts
- Preprocesses images for better OCR accuracy

### 2. **Machine Learning Model** (`src/model/classifier.py`)
- NLP preprocessing (tokenization, TF-IDF, word embeddings)
- Multi-class classification (SVM, Random Forest, or Neural Networks)
- Model training and evaluation pipelines

### 3. **REST API** (`src/api/routes.py`)
- `POST /upload` - Upload invoice PDFs
  ![WhatsApp Image 2025-10-09 at 20 49 53_d4608ce1](https://github.com/user-attachments/assets/50cfc430-4a9e-4e32-89de-ab9a415a270f)

- `GET /classified` -
  ![WhatsApp Image 2025-10-09 at 20 49 15_7951dc53](https://github.com/user-attachments/assets/1672b979-d02a-4e13-ad68-3a717ba3f0c4)
 

### 4. **Database** (`src/database/mongo_db.py`)
- MongoDB integration for storing invoice data
- Secure storage of extracted text and classifications
- Efficient querying and retrieval operations

### 5. **Utilities** (`src/utils/__init__.py`)
- Helper functions for file handling
- Data validation and sanitization
- Configuration management

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- MongoDB
- Tesseract OCR
- Required Python packages (see `requirements.txt`)

### Installation
```bash
# Clone the repository
git clone <repository-url>
cd smart-invoice-classifier

# Install dependencies
pip install -r requirements.txt

# Set up MongoDB
# Install Tesseract OCR
```

### Usage
```bash
# Start the application
python main.py

# The API will be available at http://localhost:5000
```

---

## 📊 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/upload` | Upload invoice PDF for classification |
| GET | `/api/invoices` | Get all classified invoices |
| GET | `/api/invoices/{id}` | Get specific invoice by ID |
| GET | `/api/categories` | Get available classification categories |

---

## 🛡️ Security Features

- Temporary file storage with automatic cleanup
- Input validation and sanitization
- Secure database connections
- Sensitive data masking in logs and responses

---

## 📈 Future Enhancements

- Deep learning models for improved accuracy
- Support for more file formats (images, DOCX)
- Real-time classification dashboard
- Integration with accounting software
- Advanced NLP for entity extraction (dates, amounts, vendors)
