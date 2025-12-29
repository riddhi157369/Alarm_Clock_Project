from flask import Flask, request, jsonify
from datetime import datetime
import time
import threading
import webbrowser
import os

app = Flask(__name__)

# Global variable to store the alarm time
alarm_time = None
alarm_active = False

@app.route('/')
def index():
    return "Alarm Clock Backend is running! Open the frontend HTML file in your browser."

@app.route('/set_alarm', methods=['POST'])
def set_alarm():
    global alarm_time, alarm_active
    
    data = request.get_json()
    alarm_time_str = data.get('alarm_time')
    
    if alarm_time_str:
        alarm_time = alarm_time_str
        alarm_active = True
        
        # Log the alarm setting
        current_time = datetime.now().strftime("%H:%M:%S")
        print(f"[{current_time}] Alarm set for: {alarm_time}")
        
        # Start a thread to monitor the alarm
        threading.Thread(target=monitor_alarm, daemon=True).start()
        
        return jsonify({"status": "success", "message": f"Alarm set for {alarm_time}"})
    else:
        return jsonify({"status": "error", "message": "No alarm time provided"})

@app.route('/clear_alarm', methods=['POST'])
def clear_alarm():
    global alarm_time, alarm_active
    
    alarm_time = None
    alarm_active = False
    
    current_time = datetime.now().strftime("%H:%M:%S")
    print(f"[{current_time}] Alarm cleared")
    
    return jsonify({"status": "success", "message": "Alarm cleared"})

@app.route('/alarm_ringing', methods=['POST'])
def alarm_ringing():
    current_time = datetime.now().strftime("%H:%M:%S")
    print(f"[{current_time}] ⏰ ALARM RINGING! ⏰")
    
    return jsonify({"status": "success", "message": "Alarm ringing acknowledged"})

@app.route('/stop_alarm', methods=['POST'])
def stop_alarm():
    global alarm_active
    
    alarm_active = False
    current_time = datetime.now().strftime("%H:%M:%S")
    print(f"[{current_time}] Alarm stopped")
    
    return jsonify({"status": "success", "message": "Alarm stopped"})

@app.route('/snooze_alarm', methods=['POST'])
def snooze_alarm():
    global alarm_time, alarm_active
    
    data = request.get_json()
    alarm_time_str = data.get('alarm_time')
    
    if alarm_time_str:
        alarm_time = alarm_time_str
        alarm_active = True
        
        current_time = datetime.now().strftime("%H:%M:%S")
        print(f"[{current_time}] Alarm snoozed to: {alarm_time}")
        
        # Start a thread to monitor the snoozed alarm
        threading.Thread(target=monitor_alarm, daemon=True).start()
        
        return jsonify({"status": "success", "message": f"Alarm snoozed to {alarm_time}"})
    else:
        return jsonify({"status": "error", "message": "No alarm time provided for snooze"})

def monitor_alarm():
    global alarm_time, alarm_active
    
    while alarm_active and alarm_time:
        current_time = datetime.now().strftime("%H:%M")
        
        if current_time == alarm_time:
            # Alarm time reached
            current_time_sec = datetime.now().strftime("%H:%M:%S")
            print(f"[{current_time_sec}] 🚨 BACKEND: ALARM TIME REACHED! 🚨")
            
            # Reset alarm after it rings
            alarm_active = False
            break
        
        # Check every second
        time.sleep(1)

if __name__ == '__main__':
    print("🌈 Rainbow Butterfly Alarm Clock Backend 🌈")
    print("🦋 Starting Server... 🦋")
    print("Open the frontend/alarm_clock.html file in your browser")
    print("=" * 50)
    
    # Run the Flask app
    app.run(debug=True, port=5000)