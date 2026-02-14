"""
The Eye - WhatsApp Notification Service
Handles sending alerts to management via Twilio WhatsApp API
"""

import os
from twilio.rest import Client
from typing import Optional
from datetime import datetime

class WhatsAppNotifier:
    """WhatsApp notification service using Twilio"""
    
    def __init__(self):
        """Initialize WhatsApp notifier with Twilio credentials"""
        self.client = None
        self.from_number = None
        self.initialized = False
        
        self._load_credentials()
    
    def _load_credentials(self):
        """Load Twilio credentials from environment or Streamlit secrets"""
        try:
            # Try to get from environment variables first
            account_sid = os.getenv('TWILIO_ACCOUNT_SID')
            auth_token = os.getenv('TWILIO_AUTH_TOKEN')
            from_number = os.getenv('TWILIO_WHATSAPP_FROM')
            
            # If not in environment, try Streamlit secrets
            if not account_sid:
                try:
                    import streamlit as st
                    if hasattr(st, 'secrets') and 'twilio' in st.secrets:
                        account_sid = st.secrets['twilio']['account_sid']
                        auth_token = st.secrets['twilio']['auth_token']
                        from_number = st.secrets['twilio']['whatsapp_from']
                except:
                    pass
            
            if account_sid and auth_token:
                self.client = Client(account_sid, auth_token)
                self.from_number = from_number or "whatsapp:+14155238886"  # Twilio sandbox
                self.initialized = True
                print("✅ WhatsApp notifier initialized")
            else:
                print("⚠️ Twilio credentials not found. WhatsApp alerts disabled.")
                print("💡 Set TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, and TWILIO_WHATSAPP_FROM")
                self.initialized = False
                
        except Exception as e:
            print(f"❌ Error initializing WhatsApp notifier: {str(e)}")
            self.initialized = False
    
    def send_alert(self, to_number: str, message: str) -> bool:
        """
        Send WhatsApp alert
        
        Args:
            to_number: Recipient WhatsApp number (format: +254712345678)
            message: Alert message to send
            
        Returns:
            True if sent successfully, False otherwise
        """
        if not self.initialized:
            print("⚠️ WhatsApp notifier not initialized")
            return False
        
        if not to_number:
            print("⚠️ No recipient number provided")
            return False
        
        try:
            # Format number for WhatsApp
            if not to_number.startswith('whatsapp:'):
                to_number = f"whatsapp:{to_number}"
            
            # Send message
            message_obj = self.client.messages.create(
                body=message,
                from_=self.from_number,
                to=to_number
            )
            
            print(f"✅ WhatsApp alert sent to {to_number}")
            print(f"   Message SID: {message_obj.sid}")
            return True
            
        except Exception as e:
            print(f"❌ Error sending WhatsApp alert: {str(e)}")
            return False
    
    def send_theft_alert(
        self,
        to_number: str,
        location: str = "Camera Feed",
        confidence: float = 0.0,
        detection_count: int = 0,
        timestamp: Optional[datetime] = None
    ) -> bool:
        """
        Send formatted theft detection alert
        
        Args:
            to_number: Recipient WhatsApp number
            location: Detection location/camera name
            confidence: Detection confidence score
            detection_count: Total detections today
            timestamp: Detection timestamp
            
        Returns:
            True if sent successfully
        """
        if timestamp is None:
            timestamp = datetime.now()
        
        message = (
            f"🚨 THEFT ALERT 🚨\n\n"
            f"⏰ Time: {timestamp.strftime('%Y-%m-%d %H:%M:%S')}\n"
            f"📍 Location: {location}\n"
            f"🎯 Confidence: {confidence:.1%}\n"
            f"📊 Total Detections Today: {detection_count}\n\n"
            f"⚠️ Please check CCTV immediately!\n\n"
            f"---\n"
            f"The Eye Detection System"
        )
        
        return self.send_alert(to_number, message)
    
    def test_connection(self, to_number: str) -> bool:
        """
        Test WhatsApp connection with a test message
        
        Args:
            to_number: Test recipient number
            
        Returns:
            True if test successful
        """
        test_message = (
            f"🧪 TEST MESSAGE\n\n"
            f"The Eye WhatsApp notification system is working!\n"
            f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
            f"You will receive alerts when theft is detected."
        )
        
        return self.send_alert(to_number, test_message)
