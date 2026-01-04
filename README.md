# 🧠 DS-Service (NLP Expense Processing Service)

## 📌 Overview

**DS-Service** is a Python-based microservice that converts **natural language expense text** into **structured expense data**.

It allows users to add expenses using human-friendly sentences instead of manually filling forms.

### Example Input
{
  "message": "Spent Rs.200 on groceries"
}
### Example Output
{
  "amount": "200",
  "currency": "INR",
  "merchant": "groceries",
  "user_id": "userId"
}

#🧩 Core Responsibilities
- Accept natural language expense input
- Extract:
- Amount
- Currency
- Merchant
- Attach authenticated user_id
- Publish structured expense events to Kafka
- Return parsed expense data to the caller

## 🧩 Tech Stack

- **Language**: Python  
- **Framework**: Flask  
- **Messaging**: Apache Kafka 
- **Packaging**: tar.gz
- **Containerization**: Docker
- **AI/NLP**: LLM/langchain
