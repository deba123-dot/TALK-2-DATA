import streamlit as st
from langchainFuncs import run_chain, load_csv_to_db
from openai import OpenAI
import pandas as pd

def setup_chat_backend():
    """Setup backend and initialize session state for chat"""
    client = OpenAI(api_key=st.secrets["OPENAIAPIKEY"])
    
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    return client

def display_previous_messages():
    """Display existing chat messages"""
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            if isinstance(message["content"], pd.DataFrame):
                st.dataframe(message["content"])
            else:
                st.write(message["content"])

def extract_single_value(df, query_text):
    """Extract single value from DataFrame based on query context"""
    if not isinstance(df, pd.DataFrame) or len(df) == 0:
        return None
    
    query_lower = query_text.lower()
    
    # For single cell results (aggregations like total, sum, count)
    if df.shape == (1, 1):
        value = df.iloc[0, 0]
        col_name = df.columns[0].lower()
        
        # Format based on column name and query context
        if 'cost' in col_name or 'total' in col_name or 'sum' in col_name or 'revenue' in col_name or 'price' in col_name:
            if isinstance(value, (int, float)):
                return f"💰 **${value:,.2f}**"
        elif 'count' in col_name or 'number' in col_name:
            return f"📊 **{int(value):,}** records"
        elif 'avg' in col_name or 'average' in col_name:
            if isinstance(value, (int, float)):
                return f"📈 **{value:.2f}** (average)"
        else:
            # Generic number formatting
            if isinstance(value, (int, float)):
                if value == int(value):
                    return f"**{int(value):,}**"
                else:
                    return f"**{value:.2f}**"
            else:
                return f"**{value}**"
    
    # For single row results (like "cheapest item", "most expensive", etc.)
    elif len(df) == 1:
        item_keywords = ['cheapest', 'most expensive', 'highest', 'lowest', 'best', 'worst',
                        'top', 'bottom', 'first', 'last', 'maximum', 'minimum', 'largest', 'smallest']
        
        if any(word in query_lower for word in item_keywords):
            if 'product_description' in df.columns:
                return f"**{df.iloc[0]['product_description']}**"
            elif 'product_name' in df.columns:
                return f"**{df.iloc[0]['product_name']}**"
            elif 'customer_name' in df.columns and 'customer' in query_lower:
                return f"**{df.iloc[0]['customer_name']}**"
    
    return None

def process_chat_response(chain_response, last_question):
    """Process and display chat response with smart formatting"""
    if isinstance(chain_response, pd.DataFrame):
        if len(chain_response) > 0:
            # Try to extract single value result
            single_result = extract_single_value(chain_response, last_question)
            
            if single_result:
                # Display only the result
                st.write(single_result)
                st.session_state.messages.append({"role": "assistant", "content": single_result})
            else:
                # Display as DataFrame for complex results
                st.dataframe(
                    chain_response,
                    use_container_width=True,
                    height=min(400, len(chain_response) * 35 + 50)
                )
                st.caption(f"📊 Showing {len(chain_response)} rows × {len(chain_response.columns)} columns")
                st.session_state.messages.append({"role": "assistant", "content": chain_response})
        else:
            st.write("No results found for your query.")
            st.session_state.messages.append({"role": "assistant", "content": "No results found for your query."})
    else:
        st.write(chain_response)
        st.session_state.messages.append({"role": "assistant", "content": chain_response})

def display_analyze_tab(uploaded_file):
    """Main function to display the analyze tab"""
    st.header("💬 Data Analysis Chatbot")
    
    if uploaded_file is None:
        st.info("👆 Please upload a CSV file in the sidebar to start analyzing your data!")
        st.write("""
        Once you upload a CSV file, you'll be able to:
        - Ask questions in natural language
        - Get instant answers about your data
        - View results as formatted text or interactive tables
        - Explore patterns and insights in your dataset
        """)
        return
    
    st.write("""
    **Your data is loaded and ready!** Ask me anything about your dataset using natural language.
    The chatbot will analyze your data and provide smart, formatted responses.
    """)
    
    # Setup backend
    client = setup_chat_backend()

    # Handle CSV upload FIRST (before displaying messages)
    upload_success = True
    if 'current_file' not in st.session_state or st.session_state.current_file != uploaded_file.name:
        with st.spinner("Loading CSV into database..."):
            success, table_name = load_csv_to_db(uploaded_file)
            if success:
                st.session_state.current_file = uploaded_file.name
                st.session_state.table_name = table_name
                st.success(f"Successfully loaded {uploaded_file.name} into database!")
                upload_success = True
            else:
                st.error("Failed to load CSV into database.")
                upload_success = False

    if not upload_success:
        return
    
    # Display previous messages
    display_previous_messages()
        
    # Chat input
    if prompt := st.chat_input("Ask me anything about your dataset..."):
        # Display user prompt
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Process query
        user_input_dict = {
            "input_text": prompt,
            "table_name": st.session_state.get('table_name', 'user_data'),
            "filename": uploaded_file.name
        }
        
        chain_response = run_chain(user_input_dict)
        
        # Display response
        with st.chat_message("assistant"):
            last_question = st.session_state.messages[-1]["content"] if st.session_state.messages else ""
            process_chat_response(chain_response, last_question)

        # Rerun to update the display
        st.rerun()
