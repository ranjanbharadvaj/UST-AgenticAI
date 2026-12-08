"""
UST SCADA Automated Monitoring Service
Author: Salim Al-Harthy (Turbomachinery Lead)
Monitors: K-301A Centrifugal Compressor at Fahud Central Compression
"""
import time

def monitor_compressor_vibration(equipment_tag="K-301A", threshold=4.5):
    # Connects to OPC-UA server for Fahud Compression Station
    current_vibration = 4.8  # Alert condition
    if current_vibration > threshold:
        trigger_alarm(equipment_tag, "High Vibration Warning on Tandem Dry Gas Seals")

def trigger_alarm(tag, reason):
    print(f"[ALARM] {tag}: {reason}")
