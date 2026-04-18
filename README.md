# Basic Document Q&A Bot (RAG Pipeline)

## Overview
This project is a simple Document Question Answering Bot built using a Retrieval-Augmented Generation (RAG) approach. It reads documents (TXT and PDF), stores them in a vector database, and answers user questions based on the content.

## Features
- Supports TXT and PDF documents
- Uses sentence-transformers for embeddings
- Stores data using FAISS vector database
- Retrieves relevant document chunks for answering questions
- Displays source of answers

## Tech Stack
- Python 3.11
- LangChain
- FAISS
- Sentence Transformers

## Project Structure
rag-doc-bot/
│── data/               # Documents (TXT + PDF)
│── main.py             # Main script
│── requirements.txt    # Dependencies
│── README.md           # Project documentation

## How to Run

1. Install dependencies:
pip install -r requirements.txt

2. Run indexing:
python main.py  
Enter: 1

3. Ask questions:
python main.py  
Enter: 2

## Example Questions
- What is artificial intelligence?
- What is machine learning?
- What is cloud computing?

## Notes
- The system retrieves answers only from provided documents
- If answer is not found, it may return closest matching content

## Author
Fanindra Marepalli