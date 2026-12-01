AI Product Price Finder
1. Project Description

This project is a simple AI-powered product price finder built using Python and Google Gemini.

The AI can call a Python function named get_product_price() to find product prices from a local JSON file.

2. Technologies Used
Python
Google Gemini API
Google GenAI Python SDK
JSON
VS Code
3. Project Files
main.py - Main Python program and AI tool-use loop.
products.json - Local product database.
.env - Stores the Gemini API key.
.gitignore - Protects private files from being uploaded to GitHub.
README.md - Project documentation.
4. How the Tool-Use Loop Works
Step 1: User asks a question

The user asks a question such as:

"What is the price of iPhone 15?"

Step 2: AI receives the question

The Gemini model receives the user's question and the description of the available function.

Step 3: AI decides to call a tool

The AI identifies that it needs product price information and requests the get_product_price() function.

Step 4: Python executes the function

Python reads the products.json file and searches for the requested product.

Step 5: Function returns the result

The function returns the product information, including its name, price and currency.

Step 6: Program displays the answer

The program displays the retrieved product price to the user.

5. Example Output

User: What is the price of iPhone 15?

Tool result:

Name: iPhone 15
Price: 59999
Currency: INR

AI: The price of iPhone 15 is ₹59999 INR.

6. How to Run the Project
Install Python.
Install the required libraries:

pip install google-genai python-dotenv

Create a .env file in the project folder.
Add your Gemini API key:

GEMINI_API_KEY=your_api_key_here

Open the terminal in the project folder.
Run the program:

python main.py

Ask a question about a product.
7. Security

The .env file contains a private API key. It must never be uploaded to GitHub.

The .gitignore file excludes .env from Git tracking.

8. Conclusion

This project demonstrates how an AI model can use a Python function as a tool to retrieve information from a local file.