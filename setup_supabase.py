"""
Setup script for Supabase database
Run this once to create the necessary tables
"""

import os
from supabase_config import TABLE_SCHEMAS

def print_sql_commands():
    """Print SQL commands to create tables in Supabase"""
    
    print("=" * 60)
    print("SUPABASE SETUP INSTRUCTIONS")
    print("=" * 60)
    print()
    print("1. Go to your Supabase dashboard")
    print("2. Navigate to SQL Editor")
    print("3. Run the following SQL commands:")
    print()
    
    for table_name, schema in TABLE_SCHEMAS.items():
        print(f"-- Create {table_name} table")
        print(f"CREATE TABLE IF NOT EXISTS {table_name} (")
        
        columns = []
        for column, definition in schema.items():
            columns.append(f"    {column} {definition}")
        
        print(",\n".join(columns))
        print(");")
        print()
    
    print("-- Enable Row Level Security (RLS)")
    for table_name in TABLE_SCHEMAS.keys():
        print(f"ALTER TABLE {table_name} ENABLE ROW LEVEL SECURITY;")
    
    print()
    print("-- Create policies for public access (adjust as needed)")
    for table_name in TABLE_SCHEMAS.keys():
        print(f"CREATE POLICY \"Enable all operations for {table_name}\" ON {table_name} FOR ALL USING (true);")
    
    print()
    print("=" * 60)
    print("SETUP COMPLETE!")
    print("=" * 60)
    print()
    print("After running the SQL commands:")
    print("1. Set your environment variables:")
    print("   $env:SUPABASE_URL=\"your-supabase-url\"")
    print("   $env:SUPABASE_ANON_KEY=\"your-supabase-anon-key\"")
    print()
    print("2. Run your app: streamlit run app.py")
    print()

if __name__ == "__main__":
    print_sql_commands()

