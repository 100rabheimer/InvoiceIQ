# 🚀 InvoiceIQ

> **AI-Powered Invoice Processing System**
>
> Extract structured invoice data from invoices using **OCR + LayoutLM + Machine Learning** with an interactive analytics dashboard.

---

## 📸 Preview

### Landing Page

<p align="center">
<img src="https://github.com/user-attachments/assets/e509e921-605d-4c2a-8996-fe97b86b373e" width="900"/>
</p>

---

## 🏆 Tech Badges

![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react)
![NodeJS](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=node.js)
![Express](https://img.shields.io/badge/Express-000000?style=for-the-badge&logo=express)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=for-the-badge&logo=mongodb)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python)
![LayoutLM](https://img.shields.io/badge/LayoutLM-AI-blue?style=for-the-badge)

---

# ✨ Features

- 🔐 JWT Authentication
- 📄 Invoice Upload
- 🔍 OCR using Tesseract
- 🤖 LayoutLM Data Extraction
- 🧠 AI Insights
- 📊 Analytics Dashboard
- 🔎 Search & Filter
- 📑 Pagination
- ⚠️ Duplicate Invoice Detection
- 🎯 Confidence Score
- 🕒 Invoice History
- ⚡ REST API
- 📱 Fully Responsive UI

---

# 🏗️ System Architecture

```text
Invoice Upload
      │
      ▼
 Tesseract OCR
      │
      ▼
 LayoutLM Model
      │
      ▼
 FastAPI (Python)
      │
      ▼
 Node.js API
      │
      ▼
 MongoDB
      │
      ▼
 React Dashboard
```

---

# 🖥️ Application Screenshots

## 🔐 Authentication

### Login

<img src="https://github.com/user-attachments/assets/81ad41e8-0ff7-4ce5-ad57-d8f350fa9574"/>

---

## 📊 Dashboard

<img src="https://github.com/user-attachments/assets/ddbf8e09-9b6c-4423-9e52-7aee39842441"/>

<img src="https://github.com/user-attachments/assets/0ea489ce-918b-42de-8776-3f7f57e9b03b"/>

<img src="https://github.com/user-attachments/assets/c5f244d7-804a-4f90-8f79-8558e3f10019"/>

<img src="https://github.com/user-attachments/assets/c84cda85-a10e-4b3f-86f3-0bc8ce96d47c"/>

---

# 📤 Invoice Upload

<img src="https://github.com/user-attachments/assets/eedf824d-4786-4fc7-8712-1dcce4a7a02e"/>

---

# 📑 Invoice Management

<img src="https://github.com/user-attachments/assets/2227fe77-6d67-4f42-b7e1-4b5cbc3b9bf4"/>

<img src="https://github.com/user-attachments/assets/bfabe002-6688-4934-aef3-4ceab1a7f4d7"/>

---

# 📈 Analytics Dashboard

<img src="https://github.com/user-attachments/assets/d37e95d8-593f-4d6d-821e-5453bd6033af"/>

<img src="https://github.com/user-attachments/assets/1fe0ce45-b666-4f88-90ff-934169c7d866"/>

<img src="https://github.com/user-attachments/assets/1d8284f8-a652-4640-88ef-565fe4654028"/>

---

# 🤖 AI Insights

<img src="https://github.com/user-attachments/assets/9c14fbcd-30b5-4d92-8413-68a428409962"/>

<img src="https://github.com/user-attachments/assets/cd521864-0def-433f-934a-ee7e890a1e7a"/>

<img src="https://github.com/user-attachments/assets/a4d2a3c0-2197-4772-8413-9cd9dadf9156"/>

---

# ⚙️ Tech Stack

| Layer | Technology |
|--------|------------|
| Frontend | React, Vite, Tailwind CSS |
| Backend | Node.js, Express.js |
| AI Service | Python, FastAPI, LayoutLM, Tesseract OCR |
| Database | MongoDB |
| Authentication | JWT |
| Charts | Recharts |
| Deployment | Coming Soon |

---

# 📡 REST API

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/process` | Upload and process invoice |
| GET | `/invoices` | Fetch all invoices |
| PATCH | `/invoice/:id` | Update invoice |
| DELETE | `/invoice/:id` | Delete invoice |

---

# 🚀 Getting Started

## Clone Repository

```bash
git clone https://github.com/100rabheimer/InvoiceIQ.git
```

```bash
cd InvoiceIQ
```

---

## Install Frontend

```bash
cd client
npm install
npm run dev
```

---

## Install Backend

```bash
cd server
npm install
npm start
```

---

## Run AI Service

```bash
cd ai-service

pip install -r requirements.txt

uvicorn main:app --reload
```

---

# 📌 Future Roadmap

- ☁️ Cloud Deployment
- 🐳 Docker Support
- 📄 PDF Preview
- ☁️ AWS S3 Storage
- 🔄 CI/CD Pipeline
- 📤 CSV Export
- 👥 Role-Based Access Control
- 📧 Email Notifications
- 🌐 Multi-language OCR

---

# 👨‍💻 Author

**Saurabh Pandey**

GitHub: https://github.com/100rabheimer

---

## ⭐ Support

If you found this project useful, consider giving it a **⭐ Star** on GitHub!
