#This python script runs all of the scripts in the order they need to be run for the website to run properly
import subprocess

# Start the packet sniffer
sniffer = subprocess.Popen(["python", "sniff.py"])

# Start the dashboard
dashboard = subprocess.Popen(["python", "dashb.py"])

print("All components are running!")