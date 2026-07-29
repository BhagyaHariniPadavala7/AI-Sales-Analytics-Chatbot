# AI Sales Analytics Chatbot

An AI-powered sales analytics chatbot that enables users to query an e-commerce sales dataset using natural language. The application uses locally hosted Large Language Models (Llama3 and DeepSeek-R1) through Ollama to generate Pandas queries, retrieve relevant data, and produce intelligent summaries.

---

## Overview

This project was developed as part of the **Chatbot and RAG Programming Track** assignment.

The chatbot allows users to ask questions about a sales dataset in plain English. Instead of writing Pandas queries manually, users can ask questions such as:

- What is the total profit in 2023?
- What are the top 5 products by revenue?
- What is the average discount?
- How many orders are there?

The application automatically:

- Interprets the user's question
- Generates Pandas queries using two LLMs
- Validates the generated queries
- Executes the best query
- Displays the retrieved data
- Generates summaries using both LLMs
- Compares the summaries
- Produces a unified final response

---

## Features

- Natural language interaction with a sales dataset
- Dual-LLM query generation using Llama3 and DeepSeek-R1
- Automatic Pandas query generation and execution
- Dataset field validation
- Invalid field detection
- Result count validation
- AI-generated summaries
- Dual-LLM comparison
- Discrepancy detection and resolution
- Tabular result presentation

---

## Technologies Used

- Python
- Pandas
- Requests
- Tabulate
- Ollama
- Llama3
- DeepSeek-R1

---

## Dataset

The chatbot uses a synthetic e-commerce sales dataset containing approximately one million records.

The dataset includes:

- Order ID
- Order Date
- Product ID
- Store ID
- Customer ID
- Quantity
- Unit Price
- Discount
- Revenue
- Cost
- Profit

---

## System Workflow

```text
User Question
      │
      ▼
Field Validation
      │
      ▼
Generate Pandas Query
(Llama3 & DeepSeek-R1)
      │
      ▼
Compare Generated Queries
      │
      ▼
Select Best Query
      │
      ▼
Execute Query
      │
      ▼
Display Raw Results
      │
      ▼
Generate Summaries
      │
      ▼
Compare Outputs
      │
      ▼
Resolve Discrepancies
      │
      ▼
Final Response
```

---

## Project Structure

```text
AI-Sales-Analytics-Chatbot
│
├── app.py
├── sales.csv
├── requirements.txt
├── README.md
├── harini_chatbot_report.pdf
│
└── screenshots
    ├── chatbot_intro.png
    ├── total_profit_query.png
    ├── top_products_revenue.png
    ├── invalid_field_detection.png
    ├── dual_llm_comparison.png
    └── final_summary.png
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/BhagyaHariniPadavala7/AI-Sales-Analytics-Chatbot.git
```

Navigate to the project directory:

```bash
cd AI-Sales-Analytics-Chatbot
```

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Install Ollama from:

https://ollama.com/download

Download the required models:

```bash
ollama pull llama3
ollama pull deepseek-r1
```

Start the Ollama server:

```bash
ollama serve
```

Run the application:

```bash
python app.py
```

---

## Example Questions

- What is the total profit in 2023?
- What is the total revenue?
- What are the top 5 products by revenue?
- How many orders are there?
- What is the average discount?
- Who are the top customers by profit?

---

## Screenshots

### Chatbot Introduction

![Chatbot Introduction](screenshots/chatbot_intro.png)

### Total Profit Query

![Total Profit Query](screenshots/total_profit_query.png)

### Top Products by Revenue

![Top Products](screenshots/top_products_revenue.png)


### Dual-LLM Summary Comparison

![Dual LLM Comparison](screenshots/dual_llm_comparison.png)

### Final Unified Summary

![Final Summary](screenshots/final_summary.png)

---

## Future Improvements

- Streamlit-based web interface
- Support for multiple datasets
- SQL database integration
- Data visualisation dashboards
- REST API deployment
- Vector database integration for semantic retrieval

---

## Author

Harini Padavala

GitHub: https://github.com/BhagyaHariniPadavala7
