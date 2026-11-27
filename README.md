# 🛡️ SmartShield AI
### Detect Scams. Understand Threats. Stay Protected.

**Multi-Channel Scam Detection & Risk Explanation Engine**

[![Project](https://img.shields.io/badge/Project-SmartShield%20AI-2563eb)](https://github.com/snehassneha4578-collab/SmartShield-AI)
[![Frontend](https://img.shields.io/badge/Frontend-React%20%7C%20TypeScript-61DAFB)](https://react.dev/)
[![Backend](https://img.shields.io/badge/Backend-Python%20%7C%20FastAPI-009688)](https://fastapi.tiangolo.com/)
[![OCR](https://img.shields.io/badge/OCR-Tesseract-16A34A)](https://github.com/tesseract-ocr/tesseract)

**🚀 Live Dashboard:** `ADD_PUBLIC_DEPLOYMENT_URL_HERE`

**📂 GitHub Repository:** https://github.com/snehassneha4578-collab/SmartShield-AI

---

![SmartShield AI Banner](assets/01-smartshield-ai-banner.png)

## 🔍 Introduction

Digital scams are becoming increasingly sophisticated. Fraudulent messages, deceptive URLs, and manipulated screenshots can trick users into sharing sensitive information, clicking malicious links, or making unauthorized payments.

**SmartShield AI** is a multi-channel scam detection and risk explanation platform designed to help users identify suspicious digital content before trusting it.

Users can submit messages, inspect URLs, or upload screenshots. The system analyzes suspicious indicators, calculates a heuristic risk score, classifies the risk level, and provides understandable explanations and safety recommendations.

Rather than displaying only a warning, SmartShield AI helps users understand **why something may be suspicious and what they should do next.**

## ✨ Project Overview

| Component | Description |
|---|---|
| Message Analysis | Detects suspicious language and scam indicators in messages |
| URL Inspection | Identifies potentially suspicious URL structures |
| Screenshot OCR | Extracts text from screenshots for further analysis |
| Risk Scoring | Calculates a score from 0–100 |
| Risk Classification | Categorizes results as Low, Medium, or High |
| Explanation Engine | Displays detected indicators and their significance |
| Safety Recommendations | Provides practical guidance based on analysis |

## 🧠 System Architecture

SmartShield AI follows a modular architecture connecting the frontend, backend API, three analysis engines, and a risk explanation layer.

![SmartShield AI System Architecture](assets/02-smartshield-ai-architecture.png)

**Processing pipeline:**

1. User submits a message, URL, or screenshot.
2. React frontend sends the input to the FastAPI backend.
3. The appropriate analysis engine processes the input.
4. Detected indicators contribute to the heuristic risk score.
5. The backend returns the risk classification, evidence, and recommendations.
6. The dashboard displays the analysis result.

## 🚨 Core Features

### 1. Message Scam Detection

Analyze suspicious SMS messages, emails, and chat content.

**Detection indicators include:**
- Urgent or threatening language
- Requests for OTPs and verification codes
- Password and banking credential requests
- Impersonation-related phrases
- Payment demands
- Suspicious links

**Example analysis:** A message claiming that a bank account is blocked and demanding an OTP can trigger multiple risk indicators.

![Message Analysis](assets/03-smartshield-ai-message-analysis.png)

### 2. Suspicious URL Inspection

Inspect URLs for structural characteristics that may indicate suspicious activity.

**Checks include:**
- IP-based hostnames
- URL shorteners
- Unencrypted HTTP connections
- Embedded user information
- Punycode domains
- Excessive subdomains
- Unusual ports
- Long or heavily encoded URLs

![URL Inspection](assets/04-smartshield-ai-url-inspection.png)

### 3. Screenshot OCR Analysis

Upload screenshots containing suspicious messages and extract readable text using OCR.

**Supported formats:** PNG, JPEG, WEBP

**Upload limits:**
- Maximum file size: 5 MB
- Maximum image dimensions: 20 million pixels
- OCR language: English

**Processing flow:**

Screenshot Upload → OCR Text Extraction → Message Analysis → Risk Result

![Screenshot OCR](assets/05-smartshield-ai-screenshot-ocr.png)

### 4. Risk Explanation and Recommendations

Every completed analysis can provide:

- Risk score between 0 and 100
- Low, Medium, or High classification
- Detected indicators
- Explanation of suspicious characteristics
- Recommended safety actions

**Risk classification:**

| Risk Score | Classification |
|---|---|
| 0–29 | Low |
| 30–59 | Medium |
| 60–100 | High |

*Risk scores are heuristic indicators, not statistical probabilities or guarantees that content is safe or malicious.*

## 📊 Verified Project Results

The following are verified development and integration checks, not benchmark accuracy measurements.

| Test / Check | Verified result |
|---|---|
| Backend unit tests | 18/18 passed |
| Python compilation | Successful |
| Message analysis API | HTTP 200 verified |
| URL analysis API | HTTP 200 verified |
| Screenshot OCR | Text extraction verified |
| Backend health endpoint | Healthy |
| Frontend production build | Successful |
| GitHub source publishing | Completed |

**Representative API test results:**

| Test input | Risk score | Risk level |
|---|---:|---|
| Urgent bank message requesting OTP | 50/100 | Medium |
| HTTP URL using an IP address | 45/100 | Medium |

These examples demonstrate the current rule-based detection behavior.

## 🛠️ Technology Stack

![Technology Stack](assets/06-smartshield-ai-tech-stack.png)

| Layer | Technologies |
|---|---|
| Frontend | React, TypeScript, Vite |
| Backend | Python, FastAPI |
| Image Processing | Pillow |
| OCR | pytesseract, Tesseract OCR |
| API Communication | REST API |
| Development | Git, GitHub, PowerShell |

## ⚙️ Run Locally

### Prerequisites

- Python
- Node.js and npm
- Git
- Tesseract OCR

### 1. Clone the repository

```bash
git clone https://github.com/snehassneha4578-collab/SmartShield-AI.git
cd SmartShield-AI
```

### 2. Set up the Python backend

From the project root:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install fastapi uvicorn python-multipart Pillow pytesseract
```

Install Tesseract OCR separately and ensure it is available in your system PATH.

Start the backend:

```powershell
cd backend
$env:Path = "C:\Program Files\Tesseract-OCR;" + $env:Path
& "..\.venv\Scripts\python.exe" -m uvicorn app.main:app --host 127.0.0.1 --port 8002
```

Backend API:

`http://127.0.0.1:8002`

Health check:

`http://127.0.0.1:8002/health`

API documentation:

`http://127.0.0.1:8002/docs`

### 3. Set up the frontend

Open another terminal:

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```

Open the local URL displayed by Vite in your terminal.

The frontend development server proxies API requests to the backend at port 8002.

## 🔌 API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Backend information |
| GET | `/health` | Health status |
| POST | `/api/analyze/message` | Message analysis |
| POST | `/api/analyze/url` | URL inspection |
| POST | `/api/analyze/screenshot` | Screenshot OCR and analysis |

Interactive API documentation is available at `/docs` while the backend is running.

## 🔐 Security and Limitations

- The current detection engine uses predefined heuristic rules and indicator scoring.
- Risk scores are not machine-learning predictions or probabilities.
- URL inspection analyzes URL structure; it does not visit the destination website or check live domain reputation.
- OCR extracts English text from supported screenshots; extraction quality depends on image clarity.
- A Low Risk result does not guarantee that content is safe.
- Users should verify sensitive requests through official communication channels.

## 🎯 Project Objective

SmartShield AI aims to make digital threat awareness more accessible by combining message analysis, URL inspection, screenshot text extraction, and understandable risk explanations in one interface.

**The goal is simple: help people pause, inspect, understand, and make safer digital decisions.**

---

## 👥 Project

**SmartShield AI**  
Multi-Channel Scam Detection & Risk Explanation Engine

**GitHub:** https://github.com/snehassneha4578-collab/SmartShield-AI

**Developed for:** RG HACKFEST 2026

**Team:** CyberShield AI

---

*Stay aware. Verify before you trust. Stay protected.*
