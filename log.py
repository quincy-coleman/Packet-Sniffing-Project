import sqlite3
import pandas

# Database setup
DB_NAME = "packets.db"

def create_database():
    """Initialize SQLite database and create packets table."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

#Table that will store the packet data
    cursor.execute('''CREATE TABLE IF NOT EXISTS packets (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        timestamp TEXT,
                        src_ip TEXT,
                        dst_ip TEXT,
                        protocol TEXT,
                        port INTEGER)''')
    conn.commit()
    conn.close()

def log_packet(timestamp, src_ip, dst_ip, protocol, port):
    """Insert a new packet entry into the database."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO packets (timestamp, src_ip, dst_ip, protocol, port) VALUES (?, ?, ?, ?, ?)",
                   (timestamp, src_ip, dst_ip, protocol, port))
    conn.commit()
    conn.close()

def fetch_packets(limit=30):
    """Retrieve logged packets (default: 30 packets)."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

#Grabs the last 30 packets from timestamp order
    cursor.execute("SELECT * FROM packets ORDER BY timestamp DESC LIMIT ?", (limit,))
    packets = cursor.fetchall()
    conn.close()
    return packets

def get_top_ip_talkers():
    """Retrieve top IPs that send the most packets."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT src_ip, COUNT(*) as count FROM packets GROUP BY src_ip ORDER BY count DESC LIMIT 5")
    top_ips = cursor.fetchall()
    conn.close()

#Returns the IPs with the highest packet counts
    return top_ips

# Initialize the database on first run
if __name__ == "__main__":
    create_database()

#Shows that the database is working (this is a debug mechanism)
    print("Database has been created!")