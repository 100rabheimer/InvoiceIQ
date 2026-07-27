# 🚀 InvoiceIQ

## AI-Powered Invoice Processing System

Extract structured invoice information using OCR, LayoutLM, FastAPI, Node.js and React.

---

## 📖 Project Overview

InvoiceIQ is an end-to-end AI-powered invoice processing application that automates invoice understanding from scanned images.

It combines **Tesseract OCR**, **LayoutLM**, **FastAPI**, **Node.js**, **MongoDB**, and **React** to extract structured invoice information and present it through an analytics dashboard.

---

## ✨ Features

### 🔐 Authentication
- JWT Authentication
- User Login & Registration
- Protected Routes

### 🤖 AI Processing
- OCR using Tesseract
- LayoutLM-based Information Extraction
- Confidence Score
- Duplicate Detection
- Structured JSON Output

### 📊 Dashboard
- Invoice History
- AI Insights
- Analytics Dashboard
- Search & Filter
- Pagination

---

## 🤖 AI & Machine Learning

InvoiceIQ follows a hybrid AI pipeline:

Invoice Image → Tesseract OCR → LayoutLM → Rule-Based Validation → FastAPI → Express API → MongoDB → React Dashboard

LayoutLM predicts:
- Company
- Address
- Date
- Total Amount

---

## 📸 Screenshots

### Login

<img src="https://github.com/user-attachments/assets/81ad41e8-0ff7-4ce5-ad57-d8f350fa9574"/>

### Dashboard

<img src="https://github.com/user-attachments/assets/ddbf8e09-9b6c-4423-9e52-7aee39842441"/>

<img src="https://github.com/user-attachments/assets/0ea489ce-918b-42de-8776-3f7f57e9b03b"/>

<img src="https://github.com/user-attachments/assets/c5f244d7-804a-4f90-8f79-8558e3f10019"/>

<img src="https://github.com/user-attachments/assets/c84cda85-a10e-4b3f-86f3-0bc8ce96d47c"/>

### Upload

<img src="https://github.com/user-attachments/assets/eedf824d-4786-4fc7-8712-1dcce4a7a02e"/>

### Invoice Management

<img src="https://github.com/user-attachments/assets/2227fe77-6d67-4f42-b7e1-4b5cbc3b9bf4"/>

<img src="https://github.com/user-attachments/assets/bfabe002-6688-4934-aef3-4ceab1a7f4d7"/>

### Analytics

<img src="https://github.com/user-attachments/assets/d37e95d8-593f-4d6d-821e-5453bd6033af"/>

<img src="https://github.com/user-attachments/assets/1fe0ce45-b666-4f88-90ff-934169c7d866"/>

<img src="https://github.com/user-attachments/assets/1d8284f8-a652-4640-88ef-565fe4654028"/>

### AI Insights

<img src="https://github.com/user-attachments/assets/9c14fbcd-30b5-4d92-8413-68a428409962"/>

<img src="https://github.com/user-attachments/assets/cd521864-0def-433f-934a-ee7e890a1e7a"/>

<img src="https://github.com/user-attachments/assets/a4d2a3c0-2197-4772-8413-9cd9dadf9156"/>

---

## 📂 Project Structure

```text
InvoiceIQ
├── Frontend
├── Backend
├── AI-Service
└── README.md
```

---

## ⚙️ Tech Stack

| Layer | Technologies |
|--------|--------------|
| Frontend | React, Vite, Tailwind CSS |
| Backend | Node.js, Express.js |
| AI | Python, FastAPI, LayoutLM |
| OCR | Tesseract OCR |
| Database | MongoDB |
| Authentication | JWT |

---

## 🚀 Getting Started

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

SROIE (Scanned Receipts OCR and Information Extraction)

---

## 👨‍💻 Author

**Saurabh Pandey**

GitHub: https://github.com/100rabheimer

---

## ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub.
