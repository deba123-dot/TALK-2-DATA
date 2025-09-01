import streamlit as st
import pandas as pd

def display_visualize_tab(uploaded_file):
    """Handle visualization tab functionality"""
    st.header("📈 Data Visualization")
    
    if uploaded_file is None:
        st.info("👆 Please upload a CSV file in the sidebar to enable data visualization!")
        st.write("""
        Once you upload a CSV file, you'll be able to:
        - Generate various chart types (bar, line, pie, scatter)
        - Create interactive visualizations
        - Export charts as images
        - Build custom dashboards
        """)
        return

    st.write("Create beautiful charts and graphs from your data!")

    try:
        # FIXED: Reset file buffer position and add error handling
        uploaded_file.seek(0)  # Reset file pointer to beginning
        
        # Try to read CSV with additional parameters for robustness
        df = pd.read_csv(
            uploaded_file,
            encoding='utf-8',  # Specify encoding
            skipinitialspace=True,  # Handle extra spaces
            na_values=['', 'NULL', 'null', 'N/A']  # Handle empty values
        )
        
        # Check if DataFrame is empty
        if df.empty:
            st.error("The uploaded CSV file appears to be empty.")
            return
            
        if len(df.columns) == 0:
            st.error("No columns found in the CSV file.")
            return

        # Dataset overview
        st.subheader("📊 Dataset Overview")
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Total Rows", len(df))
        with col2:
            st.metric("Total Columns", len(df.columns))
        with col3:
            st.metric("Data Size", f"{uploaded_file.size:,} bytes")

        # Show data preview
        st.subheader("📋 Data Preview")
        st.dataframe(df.head(10), use_container_width=True)

         
        # Show column info for debugging
        #st.subheader("📋 Column Information")
        #col_info = pd.DataFrame({
        #   'Column': df.columns,
        #    'Data Type': df.dtypes,
        #    'Non-Null Count': df.count(),
        #    'Sample Values': [df[col].dropna().iloc[0] if not df[col].dropna().empty else 'No data' for col in df.columns]
        #})
        #st.dataframe(col_info)
        

        # Visualization section
        create_visualization_interface(df)

    except pd.errors.EmptyDataError:
        st.error("The uploaded file is empty or contains no valid data.")
    except pd.errors.ParserError as e:
        st.error(f"Error parsing the CSV file: {str(e)}")
        st.write("💡 **Tip:** Make sure your CSV file is properly formatted with headers and data.")
    except UnicodeDecodeError:
        st.error("Error reading the file. Try saving your CSV with UTF-8 encoding.")
    except Exception as e:
        st.error(f"Unexpected error: {str(e)}")
        st.write("💡 **Debug Info:** Try uploading the file again or check if it's a valid CSV format.")

def create_visualization_interface(df):
    """Create the visualization interface with chart options"""
    st.subheader("📈 Create Visualizations")

    # Check if we have enough data for visualization
    if len(df) == 0:
        st.warning("No data available for visualization.")
        return

    # Chart type selection
    chart_type = st.selectbox(
        "Select Chart Type:",
        ["Bar Chart", "Line Chart", "Scatter Plot", "Histogram", "Box Plot"]
    )

    # Column selection based on data types
    try:
        numeric_columns = df.select_dtypes(include=['number']).columns.tolist()
        categorical_columns = df.select_dtypes(include=['object', 'category']).columns.tolist()
        
        if not numeric_columns and not categorical_columns:
            st.error("No suitable columns found for visualization.")
            return
            
    except Exception as e:
        st.error(f"Error analyzing data types: {str(e)}")
        return

    col1, col2 = st.columns(2)

    with col1:
        x_column, y_column = select_chart_columns(chart_type, numeric_columns, categorical_columns)

    with col2:
        # Chart generation button
        if st.button("Generate Chart", type="primary"):
            if x_column:  # Only generate if we have at least x_column
                generate_chart(df, chart_type, x_column, y_column)
            else:
                st.error("Please select appropriate columns for the chart.")

def select_chart_columns(chart_type, numeric_columns, categorical_columns):
    """Handle column selection based on chart type"""
    try:
        if chart_type in ["Bar Chart", "Line Chart"]:
            if not categorical_columns and not numeric_columns:
                st.error("No suitable columns available for this chart type.")
                return None, None
            x_column = st.selectbox("Select X-axis:", categorical_columns + numeric_columns)
            y_column = st.selectbox("Select Y-axis:", numeric_columns) if numeric_columns else None
            return x_column, y_column
        elif chart_type == "Scatter Plot":
            if len(numeric_columns) < 2:
                st.error("Need at least 2 numeric columns for scatter plot.")
                return None, None
            x_column = st.selectbox("Select X-axis:", numeric_columns)
            y_column = st.selectbox("Select Y-axis:", numeric_columns)
            return x_column, y_column
        elif chart_type in ["Histogram", "Box Plot"]:
            if not numeric_columns:
                st.error("No numeric columns available for this chart type.")
                return None, None
            x_column = st.selectbox("Select Column:", numeric_columns)
            return x_column, None
    except Exception as e:
        st.error(f"Error in column selection: {str(e)}")
        return None, None
    
    return None, None

def generate_chart(df, chart_type, x_column, y_column):
    """Generate the selected chart type"""
    try:
        if chart_type == "Bar Chart" and x_column and y_column:
            # Group by x_column and sum y_column
            chart_data = df.groupby(x_column)[y_column].sum().head(10)
            if not chart_data.empty:
                st.bar_chart(chart_data)
                st.success(f"Generated bar chart: {y_column} by {x_column}")
            else:
                st.error("No data available for the selected columns.")
        
        elif chart_type == "Line Chart" and x_column and y_column:
            chart_data = df.groupby(x_column)[y_column].sum()
            if not chart_data.empty:
                st.line_chart(chart_data)
                st.success(f"Generated line chart: {y_column} over {x_column}")
            else:
                st.error("No data available for the selected columns.")
        
        elif chart_type == "Scatter Plot" and x_column and y_column:
            if len(df[x_column].dropna()) > 0 and len(df[y_column].dropna()) > 0:
                st.scatter_chart(df, x=x_column, y=y_column)
                st.success(f"Generated scatter plot: {x_column} vs {y_column}")
            else:
                st.error("No valid data available for the selected columns.")
        
        elif chart_type == "Histogram" and x_column:
            if len(df[x_column].dropna()) > 0:
                st.bar_chart(df[x_column].value_counts().head(20))
                st.success(f"Generated histogram for {x_column}")
            else:
                st.error("No data available for the selected column.")
        
        else:
            st.error("Please select appropriate columns for the chosen chart type.")
            
    except Exception as e:
        st.error(f"Error generating chart: {str(e)}")
        st.write("💡 **Tip:** Make sure your selected columns contain the right data types for this chart.")
