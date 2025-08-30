import os
from twilio.rest import Client
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class SimpleAlerts:
    def _init_(self):
        # Your Twilio credentials (add to .env file)
        self.client = Client(
            os.getenv("TWILIO_SID"),
            os.getenv("TWILIO_TOKEN")
        )
        self.from_number = os.getenv("TWILIO_PHONE")
    
    def send_alert(self, to_phone, city, disaster_name, risk_level):
        """Send a simple disaster alert"""
        message = f"""🚨 PULSENET ALERT

{disaster_name.upper()} WARNING
📍 {city}
⚠ Risk: {risk_level:.0%}

Stay safe and follow local guidance.
Emergency: 108/112

- Team Fenrion"""
        
        try:
            self.client.messages.create(
                body=message,
                from_=self.from_number,
                to=to_phone
            )
            print(f"✅ Alert sent to {to_phone}")
            return True
        except Exception as e:
            print(f"❌ Failed to send SMS: {e}")
            return False

# Easy to use instance
alerts = SimpleAlerts()