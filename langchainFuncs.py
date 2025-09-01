import pandas as pd
import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.schema import StrOutputParser
from langchain.schema.runnable import RunnableLambda
from sqlalchemy import create_engine, text
import psycopg2
import psycopg2.extras
import uuid

def get_db_connection():
    """Create SQLAlchemy engine for pandas compatibility"""
    try:
        conn_string = (
            f"postgresql://{st.secrets['db_username']}:{st.secrets['db_password']}"
            f"@{st.secrets['db_host']}:{st.secrets['db_port']}/{st.secrets['db_name']}"
        )
        engine = create_engine(conn_string)
        return engine
    except Exception as e:
        st.error(f"Database connection failed: {e}")
        return None

def get_psycopg2_connection():
    """Get raw psycopg2 connection for direct SQL execution"""
    try:
        conn_params = {
            'host': st.secrets['db_host'],
            'port': st.secrets['db_port'],
            'database': st.secrets['db_name'],
            'user': st.secrets['db_username'],
            'password': st.secrets['db_password']
        }
        return conn_params
    except Exception as e:
        st.error(f"Database connection failed: {e}")
        return None

def load_csv_to_db(uploaded_file):
    """Load uploaded CSV file into PostgreSQL database using SQLAlchemy"""
    try:
        # Read CSV file
        df = pd.read_csv(uploaded_file)
        
        # Clean column names (remove spaces, special characters)
        df.columns = df.columns.str.replace(' ', '_').str.replace('[^A-Za-z0-9_]', '', regex=True)
        
        # Get SQLAlchemy engine for pandas compatibility
        engine = get_db_connection()
        if engine is None:
            return False, None
        
        # Create table name based on file name
        table_name = f"user_data_{uuid.uuid4().hex[:8]}"
        
        # Load dataframe to PostgreSQL using SQLAlchemy engine
        df.to_sql(table_name, engine, if_exists='replace', index=False, method='multi')
        
        return True, table_name
        
    except Exception as e:
        st.error(f"Error loading CSV: {e}")
        return False, None

def get_table_schema(table_name):
    """Get table schema information from PostgreSQL"""
    try:
        conn_params = get_psycopg2_connection()
        if conn_params is None:
            return "Unable to retrieve schema"
        
        with psycopg2.connect(**conn_params) as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    SELECT column_name, data_type 
                    FROM information_schema.columns 
                    WHERE table_name = %s 
                    ORDER BY ordinal_position;
                """, (table_name,))
                columns = cur.fetchall()
                
        schema_info = []
        for col_name, data_type in columns:
            schema_info.append(f"{col_name} ({data_type})")
            
        return ", ".join(schema_info)
        
    except Exception as e:
        print(f"Error getting schema: {e}")
        return "Unable to retrieve schema"

def execute_postgresql_query_direct(sql_query, table_name):
    """Execute SQL query using direct psycopg2 connection"""
    try:
        # Get connection parameters
        conn_params = get_psycopg2_connection()
        if conn_params is None:
            return pd.DataFrame({"Error": ["Database connection failed"]})
        
        # Clean query
        sql_query = sql_query.replace("``````", "").strip()
        print("Executing query:", sql_query)
        
        # Security check
        dangerous_keywords = ['DROP', 'DELETE', 'UPDATE', 'INSERT', 'CREATE', 'ALTER', 'TRUNCATE']
        sql_upper = sql_query.upper()
        for keyword in dangerous_keywords:
            if keyword in sql_upper and not sql_upper.startswith('SELECT'):
                return pd.DataFrame({"Error": ["Only SELECT queries are allowed for security reasons."]})
        
        # Execute with psycopg2
        with psycopg2.connect(**conn_params) as conn:
            with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
                cur.execute(sql_query)
                rows = cur.fetchall()
                
        # Convert to DataFrame
        if rows:
            df = pd.DataFrame([dict(row) for row in rows])
            return df
        else:
            return pd.DataFrame({"Message": ["No results found."]})
            
    except Exception as e:
        return pd.DataFrame({"Error": [f"Query failed: {str(e)}"]})

def run_chain(user_input):
    """Main function to process natural language and execute SQL"""
    table_name = user_input.get('table_name', 'user_data')
    input_text = user_input.get('input_text', '')
    
    # Get table schema
    schema = get_table_schema(table_name)
    
    # Initialize LLM
    llm = ChatOpenAI(model="gpt-4o", api_key=st.secrets["OPENAIAPIKEY"])
    
    # Create SQL generation prompt
    sql_prompt = PromptTemplate.from_template(
        """You are a PostgreSQL expert. Convert the natural language question into a PostgreSQL query.
        
        Database Information:
        Table: {table_name}
        Columns: {schema}
        
        User Question: {input_text}
        
        IMPORTANT RULES:
        1. Return ONLY the SQL query without any formatting
        2. Do NOT use markdown code blocks or backticks
        3. Use PostgreSQL syntax
        4. Table name is '{table_name}'
        5. For text searches, use ILIKE with wildcards (%) for case-insensitive search
        6. Always use proper SQL syntax with SELECT, FROM, WHERE, etc.
        7. Limit results to 100 rows unless specified otherwise
        8. For aggregations, use appropriate GROUP BY clauses
        
        Return only the raw SQL query:"""
    ).partial(table_name=table_name, schema=schema)
    
    # Create runnable lambda for SQL execution
    execute_sql = RunnableLambda(lambda query: execute_postgresql_query_direct(query, table_name))
    
    # Create the chain: prompt -> LLM -> SQL parser -> SQL execution
    chain = sql_prompt | llm | StrOutputParser() | execute_sql
    
    # Execute the chain
    response = chain.invoke(user_input)
    
    print("Final response:")
    print(response)
    
    return response
