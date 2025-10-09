from pymongo import MongoClient
from datetime import datetime

client = MongoClient("mongodb+srv://venishpaneliya456_db_user:5m6OPh2kax8bvW0k@cluster0.049jysy.mongodb.net/invoice_db?retryWrites=true&w=majority")
db = client['invoice_db']
collection = db['invoices']

def save_invoice(invoice_id, file_name, text, category, confidence):
    doc = {
        "invoiceId": invoice_id,
        "fileName": file_name,
        "extractedText": text,
        "predictedCategory": category,
        "confidenceScore": confidence,
        "createdAt": datetime.utcnow()
    }
    collection.insert_one(doc)
    return str(doc['_id'])

def get_all_invoices():
    return list(collection.find({}, {'_id': 0}))
