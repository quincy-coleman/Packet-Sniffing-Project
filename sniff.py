# Import sniff whcih will be used to capture packets
from scapy.all import sniff

# SQLite will be used for the Database
import sqlite3

import atexit

#The datetime import will allow for timestamping databases
from datetime import datetime

# Initialize database and connecting to SQLite database
conn = sqlite3.connect('packets.db')
cursor = conn.cursor()

#Creating table in packets.db to store packets if there is not already one
cursor.execute('''CREATE TABLE IF NOT EXISTS packets 
                (timestamp TEXT, src_ip TEXT, dst_ip TEXT, protocol TEXT, port INTEGER)''')
conn.commit()

#Find existing db reocrds
cursor.execute("SELECT COUNT(*) FROM packets;")
print(cursor.fetchall())

# This function will capture packets and store them
def process_packet(packet):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    src_ip = packet[0][1].src
    dst_ip = packet[0][1].dst
    protocol = packet.proto if hasattr(packet, 'proto') else 'Unknown'
    port = packet.sport if hasattr(packet, 'sport') else 'N/A'
    
    # Inserts packet data into db
    cursor.execute("INSERT INTO packets VALUES (?, ?, ?, ?, ?)", (timestamp, src_ip, dst_ip, protocol, port))
    conn.commit()

#Function that closes db when the script is terminated
def close_db():
    conn.close()
    print("Database connection closed!")

#Runs the close_db function when program is terminated
atexit.register(close_db)

# Begins the sniffing process
sniff(prn=process_packet, filter="ip", store=False)
