# Offline Customer Support Chatbot using Ollama and Llama 3.2
Project Overview
This project demonstrates the development of an offline customer support chatbot for an e-commerce platform using the Llama 3.2 (3B) model powered by Ollama.

The chatbot is capable of answering common customer queries such as order tracking, returns, refunds, and account issues without relying on external APIs.

Objectives
Build a local AI chatbot using Ollama
Compare zero-shot and one-shot prompting techniques
Ensure data privacy by running the model offline
Evaluate chatbot performance using defined metrics

Technologies Used
Python
Ollama
Llama 3.2 (3B)
Requests library

Project Structure
chatbot_project/ │ ├── prompts/ │ ├── zero_shot_template.txt │ ├── one_shot_template.txt │ ├── eval/ │ └── results.md │ ├── chatbot.py ├── setup.md ├── report.md └── README.md

Features
Offline chatbot (no internet required after setup)
Uses local LLM (Llama 3.2)
Supports zero-shot and one-shot prompting
Generates evaluation results automatically
Simple and easy to run

How to Run
Start Ollama: ollama run llama3.2:3b

Run the chatbot script:

python chatbot.py

View results:
eval/results.md

Evaluation
The chatbot responses are evaluated based on:

Relevance
Coherence
Helpfulness

Outcome
Successfully built an offline chatbot
Compared prompt engineering techniques
Demonstrated real-world customer support use case

