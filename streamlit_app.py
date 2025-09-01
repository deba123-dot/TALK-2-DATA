import streamlit as st
from home import display_home_tab
from analyze import display_analyze_tab
from visualize import display_visualize_tab

def setup_sidebar():
    """Setup sidebar with file uploader"""
    st.sidebar.title("Dataset Upload")
    uploaded_file = st.sidebar.file_uploader(
        "Upload your CSV file:",
        type=['csv'],
        help="Upload a CSV file to analyze"
    )
    
    # Show file info if uploaded
    if uploaded_file is not None:
        st.sidebar.success(f"File uploaded: {uploaded_file.name}")
        st.sidebar.write(f"Size: {uploaded_file.size:,} bytes")
    
    return uploaded_file

def main():
    """Main application function with clean tab handling"""
    # Setup page config
    st.set_page_config(
        page_title="TALK-2-DATA",
        page_icon="📊",
        layout="wide"
    )
    
    # Setup sidebar
    uploaded_file = setup_sidebar()
    
    # Main title
    st.title("📊 TALK-2-DATA")
    
    # Create tabs
    tab1, tab2, tab3 = st.tabs(["🏠 Home", "💬 Analyze", "📈 Visualize"])
    
    with tab1:
        display_home_tab()
    
    with tab2:
        display_analyze_tab(uploaded_file)
    
    with tab3:
        display_visualize_tab(uploaded_file)

if __name__ == "__main__":
    main()
