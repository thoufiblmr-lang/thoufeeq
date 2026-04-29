import sqlite3
import datetime
import os

DB_PATH = "grid_data.db"

def init_db():
    """Initializes the database with necessary tables."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Table for hourly telemetry snapshots
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS telemetry (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            sim_hour INTEGER,
            total_load REAL,
            renewables REAL,
            weather TEXT
        )
    ''')
    
    # Table for incident logs
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            sector TEXT,
            event_type TEXT,
            description TEXT
        )
    ''')
    
    conn.commit()
    conn.close()

def log_telemetry(sim_hour, total_load, renewables, weather):
    """Logs a snapshot of grid metrics."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO telemetry (sim_hour, total_load, renewables, weather)
        VALUES (?, ?, ?, ?)
    ''', (sim_hour, total_load, renewables, weather))
    conn.commit()
    conn.close()

def log_incident(sector, event_type, description):
    """Logs an incident event."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO incidents (sector, event_type, description)
        VALUES (?, ?, ?)
    ''', (sector, event_type, description))
    conn.commit()
    conn.close()

def get_recent_history(limit=24):
    """Retrieves the most recent telemetry snapshots."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT sim_hour, total_load, renewables FROM telemetry
        ORDER BY timestamp DESC LIMIT ?
    ''', (limit,))
    rows = cursor.fetchall()
    conn.close()
    # Return in chronological order
    return rows[::-1]

def get_all_incidents(limit=10):
    """Retrieves recent incidents."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT timestamp, sector, event_type, description FROM incidents
        ORDER BY timestamp DESC LIMIT ?
    ''', (limit,))
    rows = cursor.fetchall()
    conn.close()
    return rows
