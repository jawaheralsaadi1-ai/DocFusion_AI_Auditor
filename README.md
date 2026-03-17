# DocFusion: Operation Intelligent Documents
### Rihal CodeStacker 2026 - ML Challenge

##  Project Overview
DocFusion is an intelligent document processing pipeline designed to automate the auditing of financial documents (receipts/invoices). Unlike traditional OCR tools, DocFusion employs a **Dual-Layer Validation** approach to ensure document integrity and detect potential forgeries.

##  Key Features
- **Visual Forensic Analysis:** Uses Laplacian Variance to detect digital artifacts and noise inconsistencies, identifying potential digital tampering.
- **Logical Cross-Validation:** An intelligent engine that verifies the mathematical consistency of extracted totals against individual line items.
- **Automated Risk Grading:** Classifies documents into three categories:
  - 🟢 **Verified:** Visually and logically sound.
  - 🟡 **Review Required:** Potential low-quality scan or minor inconsistency.
  - 🔴 **Suspicious:** High probability of tampering or logical error.

##  Tech Stack
- **Language:** Python 3.x
- **Core Engine:** OpenCV (Image Forensics), NumPy (Data Processing), Regex (Entity Extraction).
- **Interface:** Streamlit (Professional Auditor Dashboard).
- **Data:** SROIE Dataset.

## 📊 Performance
- **Speed:** Processed 347 documents in ~12 seconds.
- **Scalability:** Built with modular `solution.py` for easy integration into enterprise systems.

## ⚙️ How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Process the batch: Run the processing notebook or script.
3. Launch Dashboard: `streamlit run app.py`