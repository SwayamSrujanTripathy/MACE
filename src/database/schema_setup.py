from db_connectors import execute_query

def init_db():
    print("⚙️ Initializing Database...")
    
    # Table 1: Material Rates (CPWD)
    q1 = """
    CREATE TABLE IF NOT EXISTS material_rates (
        id SERIAL PRIMARY KEY,
        item_code VARCHAR(50) UNIQUE,
        description TEXT,
        unit VARCHAR(20),
        rate DECIMAL(10, 2),
        source VARCHAR(50) DEFAULT 'CPWD_2024'
    );
    """
    
    # Table 2: Tool Cache (Python Scripts)
    q2 = """
    CREATE TABLE IF NOT EXISTS tool_cache (
        tool_id VARCHAR(100) PRIMARY KEY,
        code TEXT NOT NULL,
        hits INTEGER DEFAULT 0
    );
    """
    
    execute_query(q1)
    execute_query(q2)
    
    # Seed Data
    seed = """
    INSERT INTO material_rates (item_code, description, unit, rate) VALUES
    ('M001', 'Bitumen VG-30', 'kg', 58.50),
    ('M002', 'Thermoplastic Paint', 'sqm', 450.00),
    ('M003', 'Retro-Reflective Sheeting', 'sqm', 1850.00)
    ON CONFLICT (item_code) DO NOTHING;
    """
    execute_query(seed)
    print("✅ Database Ready.")

if __name__ == "__main__":
    init_db()