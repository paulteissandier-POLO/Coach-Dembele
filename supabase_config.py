"""
Supabase Configuration for Training Ground App
"""

import os
from supabase import create_client, Client
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Supabase Configuration
SUPABASE_URL = os.getenv('SUPABASE_URL', '')
SUPABASE_KEY = os.getenv('SUPABASE_ANON_KEY', '')

# Initialize Supabase client
def get_supabase_client() -> Client:
    """Get Supabase client instance"""
    if not SUPABASE_URL or not SUPABASE_KEY:
        raise ValueError("Supabase URL and Key must be set as environment variables")
    
    return create_client(SUPABASE_URL, SUPABASE_KEY)

# Database table names
TABLES = {
    'habits': 'habits',
    'habit_logs': 'habit_logs', 
    'pre_match_checks': 'pre_match_checks',
    'rewards': 'rewards',
    'badges': 'badges'
}

# Table schemas for Supabase
TABLE_SCHEMAS = {
    'habits': {
        'id': 'text PRIMARY KEY',
        'name': 'text NOT NULL',
        'description': 'text',
        'emoji': 'text',
        'metaphor': 'text',
        'coins': 'integer DEFAULT 5',
        'created_at': 'timestamp with time zone DEFAULT now()',
        'updated_at': 'timestamp with time zone DEFAULT now()'
    },
    'habit_logs': {
        'id': 'serial PRIMARY KEY',
        'habit_id': 'text REFERENCES habits(id)',
        'date': 'date NOT NULL',
        'completed': 'boolean DEFAULT false',
        'notes': 'text',
        'created_at': 'timestamp with time zone DEFAULT now()'
    },
    'pre_match_checks': {
        'id': 'serial PRIMARY KEY',
        'date': 'date NOT NULL UNIQUE',
        'mood': 'integer CHECK (mood >= 1 AND mood <= 10)',
        'energy': 'integer CHECK (energy >= 1 AND energy <= 10)',
        'focus': 'integer CHECK (focus >= 1 AND focus <= 10)',
        'confidence': 'integer CHECK (confidence >= 1 AND confidence <= 10)',
        'notes': 'text',
        'created_at': 'timestamp with time zone DEFAULT now()'
    },
    'rewards': {
        'id': 'serial PRIMARY KEY',
        'name': 'text NOT NULL',
        'description': 'text',
        'cost': 'integer NOT NULL',
        'purchased': 'boolean DEFAULT false',
        'purchased_at': 'timestamp with time zone',
        'created_at': 'timestamp with time zone DEFAULT now()'
    },
    'badges': {
        'id': 'serial PRIMARY KEY',
        'name': 'text NOT NULL',
        'description': 'text',
        'icon': 'text',
        'requirement': 'text',
        'earned': 'boolean DEFAULT false',
        'earned_at': 'timestamp with time zone',
        'created_at': 'timestamp with time zone DEFAULT now()'
    }
}
