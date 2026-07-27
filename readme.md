# 🚀 InvoiceIQ

> **AI-Powered Invoice Processing System**

An end-to-end **Document AI** platform that extracts structured invoice information using **Tesseract OCR + LayoutLM**, stores the results in **MongoDB**, and visualizes business insights through a modern **React dashboard**.

---

## 📸 Preview

<img src="https://github.com/user-attachments/assets/e509e921-605d-4c2a-8996-fe97b86b373e" width="100%"/>

---

## ✨ Features

### 🔐 Authentication
- JWT Authentication
- Protected Routes
- Secure Login

### 🤖 AI Processing
- OCR with Tesseract
- LayoutLM Entity Extraction
- Confidence Score
- Duplicate Detection
- Rule-based Validation

### 📊 Dashboard
- Analytics
- AI Insights
- Search & Filter
- Pagination
- Invoice History

---

## 🧠 AI Pipeline

```text
Invoice Image
      │
      ▼
Tesseract OCR
      │
      ▼
LayoutLM (microsoft/layoutlm-base-uncased)
      │
      ▼
Entity Extraction
      │
      ▼
Rule Validation
      │
      ▼
Structured JSON
      │
      ▼
FastAPI
      │
      ▼
Express.js API
      │
      ▼
MongoDB
      │
      ▼
React Dashboard
```

---

## 🏗️ Architecture

```mermaid
flowchart TD
A[Invoice Image]-->B[Tesseract OCR]
B-->C[LayoutLM]
C-->D[Post Processing]
D-->E[FastAPI]
E-->F[Node API]
F-->G[(MongoDB)]
G-->H[React Dashboard]
```

---

# 📸 Application Showcase

## 🔐 Login

<img src="https://github.com/user-attachments/assets/81ad41e8-0ff7-4ce5-ad57-d8f350fa9574"/>

## 📊 Dashboard

<img src="https://github.com/user-attachments/assets/ddbf8e09-9b6c-4423-9e52-7aee39842441"/>
<img src="https://github.com/user-attachments/assets/0ea489ce-918b-42de-8776-3f7f57e9b03b"/>
<img src="https://github.com/user-attachments/assets/c5f244d7-804a-4f90-8f79-8558e3f10019"/>
<img src="https://github.com/user-attachments/assets/c84cda85-a10e-4b3f-86f3-0bc8ce96d47c"/>

## 📤 Upload

<img src="https://github.com/user-attachments/assets/eedf824d-4786-4fc7-8712-1dcce4a7a02e"/>

## 📑 Invoices

<img src="https://github.com/user-attachments/assets/2227fe77-6d67-4f42-b7e1-4b5cbc3b9bf4"/>
<img src="https://github.com/user-attachments/assets/bfabe002-6688-4934-aef3-4ceab1a7f4d7"/>

## 📈 Analytics

<img src="https://github.com/user-attachments/assets/d37e95d8-593f-4d6d-821e-5453bd6033af"/>
<img src="https://github.com/user-attachments/assets/1fe0ce45-b666-4f88-90ff-934169c7d866"/>
<img src="https://github.com/user-attachments/assets/1d8284f8-a652-4640-88ef-565fe4654028"/>

## 🤖 AI Insights

<img src="https://github.com/user-attachments/assets/9c14fbcd-30b5-4d92-8413-68a428409962"/>
<img src="https://github.com/user-attachments/assets/cd521864-0def-433f-934a-ee7e890a1e7a"/>
<img src="https://github.com/user-attachments/assets/a4d2a3c0-2197-4772-8413-9cd9dadf9156"/>

---

## ⚙️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React, Vite, Tailwind CSS |
| Backend | Node.js, Express |
| AI | Python, FastAPI, LayoutLM |
| OCR | Tesseract OCR |
| Database | MongoDB |
| Auth | JWT |

---

## 🚀 Installation

```bash
git clone https://github.com/100rabheimer/InvoiceIQ.git
cd InvoiceIQ
```

### Frontend
```bash
cd Frontend
npm install
npm run dev
```

### Backend
```bash
cd Backend
npm install
npm start
```

### AI Service
```bash
cd AI-Service
pip install -r requirements.txt
uvicorn main:app --reload
```

---

## 📚 Dataset

- SROIE 2019
- LayoutLM fine-tuned for invoice entity extraction.

---

## 🔮 Roadmap

- Docker
- AWS S3
- PDF Preview
- CI/CD
- CSV Export
- RBAC

---

## 👨‍💻 Author

**Saurabh Pandey**

GitHub: https://github.com/100rabheimer

---

## ⭐ Support

If you like this project, please give it a ⭐ on GitHub.
