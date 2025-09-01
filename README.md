# TALK-2-DATA

📊 Overview
TALK-2-DATA is an intelligent AI-powered web application that enables users to analyze and visualize CSV datasets through natural language queries. Built with Streamlit and powered by LangChain + OpenAI GPT-4, it converts plain English questions into SQL queries for PostgreSQL databases, making data analysis accessible to users without SQL expertise.

✨ Key Features
🤖 AI-Powered Analysis: Ask questions in plain English and get instant insights

📈 Smart Data Visualization: Generate interactive charts (bar, line, scatter, histogram, box plots)

🔄 Automatic Data Loading: Upload CSV files and automatically load into PostgreSQL

💬 Conversational Interface: Chat-based interaction with intelligent response formatting

🔒 Secure Processing: Data stays in your local PostgreSQL database

📊 Multi-format Results: Single-value answers, formatted tables, and visual charts

🏗️ Modular Architecture: Clean separation with Home, Analyze, and Visualize tabs

🚀 Quick Start
Prerequisites
Python 3.8+

PostgreSQL database

OpenAI API key

Installation
Clone the repository

bash
git clone https://github.com/your-username/talk-2-data.git
cd talk-2-data
Create and activate virtual environment

bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
Install dependencies

bash
pip install -r requirements.txt
Setup configuration
Create a .streamlit/secrets.toml file:

text
OPENAIAPIKEY = "your-openai-api-key"
db_host = "localhost"
db_port = "5432"
db_name = "your-database-name"
db_username = "your-username"
db_password = "your-password"
Run the application

bash
streamlit run streamlit_app.py
📖 Usage
1. Upload Data
Use the sidebar to upload your CSV file

Data is automatically loaded into PostgreSQL

2. Analyze Data
Navigate to the "Analyze" tab and ask questions like:

"What are the total sales for 2024?"

"Which product has product id as 110?"

"Show me the top 10 customers by revenue"

"What's the average order value?"

3. Visualize Data
Go to the "Visualize" tab to:

Create interactive charts and graphs

Explore data distributions

Generate custom visualizations

🛠️ Technologies Used
Category	Technology
Framework	Streamlit
Language	Python 3.8+
AI/ML	LangChain, OpenAI GPT-4o
Database	PostgreSQL
Data Processing	Pandas, NumPy
Visualization	Streamlit Charts
Database ORM	SQLAlchemy, psycopg2
📁 Project Structure
text
talk-2-data/
├── streamlit_app.py      # Main application entry point
├── home.py              # Home tab content
├── analyze.py           # Chat analysis functionality
├── visualize.py         # Data visualization components
├── langchainFuncs.py    # LangChain integration and DB functions
├── requirements.txt     # Python dependencies
├── .gitignore          # Git ignore rules
├── .streamlit/
│   └── secrets.toml    # Configuration secrets
└── README.md           # This file
🔧 Configuration
Database Setup
Install PostgreSQL

Create a new database for the application

Update connection details in secrets.toml

API Keys
Get an OpenAI API key from OpenAI Platform

Add it to your secrets.toml file

🌟 Example Queries
Sales Analysis:

"What are the sales for the year 2024?" → 💰 $12,226.12

"Which customer spent the most money?"

"Show me monthly sales trends"

Product Analysis:

"Which product has product id as 110?" → Webcam 1080p

"What are the top selling products?"

"Find products costing more than $100"

Customer Insights:

"Who are the top 5 customers by revenue?"

"Show me customer purchase patterns"

"Average order value by customer"

🔒 Security Features
Only SELECT queries allowed (prevents data modification)

Parameterized queries to prevent SQL injection

Local database storage (data never leaves your environment)

API keys stored in secure configuration files

🚨 Important Security Note
Never commit your secrets.toml file to version control! It contains sensitive information like API keys and database credentials.

🤝 Contributing
Fork the repository

Create a feature branch (git checkout -b feature/amazing-feature)

Commit your changes (git commit -m 'Add amazing feature')

Push to the branch (git push origin feature/amazing-feature)

Open a Pull Request

📄 License
This project is licensed under the MIT License - see the LICENSE file for details.

🐛 Troubleshooting
Common Issues
1. Database Connection Failed

Check PostgreSQL is running

Verify connection details in secrets.toml

Ensure database exists

2. OpenAI API Errors

Verify API key is valid and has credits

Check network connectivity

Ensure proper API key format

3. File Upload Issues

Check CSV file format and encoding (UTF-8 recommended)

Ensure file size is reasonable

Verify column headers are present

📞 Support
If you encounter any issues or have questions:

Check the Issues page

Create a new issue with detailed description

Include error messages and system information

Made with ❤️ using Streamlit and AI
