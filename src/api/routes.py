from flask import Blueprint, request, jsonify
import os
from datetime import datetime
from src.extract.pdf_extractor import extract_text_from_pdf
from src.model.classifier import predict_invoice
from src.database.mongo_db import save_invoice, get_all_invoices
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = 'tmp_uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

routes = Blueprint('routes', __name__)

@routes.route('/upload', methods=['POST'])
def upload_invoices():
    if 'invoiceFiles' not in request.files:
        return jsonify({"error": "No files uploaded"}), 400

    files = request.files.getlist('invoiceFiles')
    if not files:
        return jsonify({"error": "No files uploaded"}), 400

    results = []

    for file in files:
        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)

        text, invoice_id = extract_text_from_pdf(filepath)
        if not text:
            results.append({
                "fileName": filename,
                "error": "Failed to extract text"
            })
            os.remove(filepath)
            continue

        category, confidence = predict_invoice(text)
        db_id = save_invoice(invoice_id, filename, text, category, confidence)

        results.append({
            "invoiceId": invoice_id,
            "fileName": filename,
            "predictedCategory": category,
            "confidenceScore": confidence,
            "createdAt": datetime.utcnow().isoformat() + "Z"
        })

        os.remove(filepath)

    return jsonify(results), 200


@routes.route('/classified', methods=['GET'])
def classified_invoices():
    invoices = get_all_invoices()
    return jsonify(invoices)
