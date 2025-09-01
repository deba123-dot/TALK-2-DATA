import streamlit as st

def display_home_tab():
    """Display the home tab content with project information"""
    
    st.header("Welcome to TALK-2-DATA")
    st.subheader("Your AI-Powered Data Analysis Assistant")
    
    st.write("""
    **TALK-2-DATA** is an intelligent chatbot that helps you analyze your CSV data using natural language queries.
    Simply upload your CSV file and start asking questions about your data - no SQL knowledge required!
    """)
    
    # Features section
    st.subheader("✨ Key Features")
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("🤖 **AI-Powered Analysis**")
        st.write("Ask questions in plain English")
        st.write("")
        st.write("📊 **Smart Results**")
        st.write("Get formatted answers and tables")
        st.write("")
        st.write("🔒 **Secure & Private**")
        st.write("Your data stays in your database")
    
    with col2:
        st.write("⚡ **Fast Processing**")
        st.write("Powered by PostgreSQL & GPT-4o")
        st.write("")
        st.write("📈 **Data Visualization**")
        st.write("Generate charts and graphs")
        st.write("")
        st.write("📋 **Easy to Use**")
        st.write("No technical expertise needed")
    
    # How to use section
    st.subheader("🚀 How to Get Started")
    st.write("""
    1. **Upload** your CSV file using the sidebar
    2. **Navigate** to the 'Analyze' tab to chat with your data
    3. **Ask questions** like "What's the total sales?" or "Show me top customers"
    4. **Visualize** your data in the 'Visualize' tab
    """)
    
    # Sample questions
    st.subheader("💡 Example Questions You Can Ask")
    st.write("""
    - "What are the top 10 products by sales?"
    - "Which customer spent the most money?"
    - "Show me all transactions from 2025"
    - "What's the average order value?"
    - "Find all products that cost more than $100"
    """)
