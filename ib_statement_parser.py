"""
Interactive Brokers Statement Parser
Utilities for parsing IB activity statement CSV files
"""

import pandas as pd


def load_ib_statement(filepath):
    """
    Load an Interactive Brokers statement CSV file.
    
    Handles varying column counts across different sections of the statement.
    
    Args:
        filepath: Path to the IB statement CSV file
        
    Returns:
        DataFrame with all statement data
    """
    # Find the maximum number of columns in the file
    with open(filepath, 'r') as f:
        max_cols = max(len(line.split(',')) for line in f)
    
    # Create column names for all columns
    column_names = ['Statement', 'Header', 'Field Name', 'Field Value'] + \
                   [f'Extra_{i}' for i in range(1, max_cols - 3)]
    
    # Read CSV with all columns
    df = pd.read_csv(filepath, names=column_names, header=None, skiprows=1)
    
    return df


def create_statement_tables(df):
    """
    Split the statement DataFrame into separate tables by statement type.
    
    Args:
        df: DataFrame from load_ib_statement()
        
    Returns:
        Dictionary where keys are lowercase table names and values are DataFrames
        
    Example:
        tables = create_statement_tables(df)
        mtm_table = tables['mark-to-market_performance_summary']
    """
    statement_tables = {}
    
    # Get unique statement values
    unique_statements = df['Statement'].unique()
    
    for statement_name in unique_statements:
        # Filter rows for this statement
        statement_df = df[df['Statement'] == statement_name].copy()
        # Reset index for cleaner dataframe
        statement_df.reset_index(drop=True, inplace=True)
        # Create lowercase table name as key
        table_name = statement_name.replace(' ', '_').replace('/', '_').lower()
        # Store in dictionary with lowercase table name as key
        statement_tables[table_name] = statement_df
    
    return statement_tables


def create_statement_variables(statement_tables):
    """
    Create individual dataframe variables for each statement table.
    
    This creates global variables in the calling scope, allowing direct access
    to each statement table by name (e.g., account_information, open_positions).
    
    Args:
        statement_tables: Dictionary from create_statement_tables()
        
    Returns:
        List of variable names created
        
    Example:
        df, tables = parse_ib_statement('statement.csv')
        create_statement_variables(tables)
        # Now you can access: account_information, open_positions, etc.
    """
    import inspect
    
    # Get the caller's global namespace
    caller_globals = inspect.currentframe().f_back.f_globals
    
    created_vars = []
    for table_name, table_df in statement_tables.items():
        caller_globals[table_name] = table_df
        created_vars.append(table_name)
    
    return created_vars


def get_statement_summary(df):
    """
    Create a summary DataFrame showing all statement types and their row counts.
    
    Args:
        df: DataFrame from load_ib_statement()
        
    Returns:
        DataFrame with columns: Statement Name, Table Name, Row Count
    """
    summary = pd.DataFrame([
        {
            'Statement Name': statement_name,
            'Table Name': statement_name.replace(' ', '_').replace('/', '_').lower(),
            'Row Count': len(df[df['Statement'] == statement_name])
        }
        for statement_name in df['Statement'].unique()
    ])
    
    return summary


def parse_ib_statement(filepath, create_globals=False):
    """
    Complete parsing of an IB statement file.
    
    Args:
        filepath: Path to the IB statement CSV file
        create_globals: If True, creates global variables for each statement table
        
    Returns:
        Tuple of (raw_df, statement_tables_dict)
        
    Example:
        # Basic usage - access via dictionary
        df, tables = parse_ib_statement('statement.csv')
        mtm = tables['mark-to-market_performance_summary']
        
        # Or create individual variables automatically
        df, tables = parse_ib_statement('statement.csv', create_globals=True)
        # Now you can access: account_information, open_positions, etc.
        
        # Or create variables manually after parsing
        df, tables = parse_ib_statement('statement.csv')
        create_statement_variables(tables)
    """
    df = load_ib_statement(filepath)
    tables = create_statement_tables(df)
    
    if create_globals:
        create_statement_variables(tables)
    
    return df, tables
