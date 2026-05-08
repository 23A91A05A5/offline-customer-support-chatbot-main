Setup Instructions
1. Install Ollama
Download and install Ollama from: https://ollama.com

Verify installation:

ollama --version

2. Pull Llama Model
Download the model:

ollama pull llama3.2:3b

3. Set Model Storage (Optional)
To store models in another drive:

setx OLLAMA_MODELS E:\ollama_models

4. Create Virtual Environment (Optional)
python -m venv venv venv\Scripts\activate

5. Install Required Libraries
pip install requests

6. Run Ollama Server
ollama run llama3.2:3b

7. Run Chatbot
Navigate to project folder:

cd chatbot_project

Run:

python chatbot.py

8. View Results
Open:

eval/results.md

⚠️ Notes
Ensure Ollama is running before executing the script
First run may take time due to model loading
Performance depends on system hardware