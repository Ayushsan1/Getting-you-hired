import os
from typing import Optional

class MessagingService:
    """
    Backend-only messaging service.
    Attempts SMS via Twilio if environment variables are set; otherwise logs to a file.
    Env vars used:
      - TWILIO_ACCOUNT_SID
      - TWILIO_AUTH_TOKEN
      - TWILIO_FROM_NUMBER  (E.g., +1234567890)
      - TWILIO_WHATSAPP_FROM (Optional, e.g., whatsapp:+14155238886)
    """

    def __init__(self):
        self.account_sid = os.getenv('TWILIO_ACCOUNT_SID')
        self.auth_token = os.getenv('TWILIO_AUTH_TOKEN')
        self.from_number = os.getenv('TWILIO_FROM_NUMBER')
        self.whatsapp_from = os.getenv('TWILIO_WHATSAPP_FROM')
        self._twilio_client = None
        if self.account_sid and self.auth_token:
            try:
                from twilio.rest import Client  # type: ignore
                self._twilio_client = Client(self.account_sid, self.auth_token)
            except Exception:
                self._twilio_client = None

    def send_resume_guidance(self, phone: str, job_profile: str, template_url: str) -> bool:
        """Compose and send a guidance message with a template link."""
        if not phone:
            return False

        # Compose concise guidance message
        guidance = (
            "Resume structure: 1) Summary (2–3 lines), 2) Skills (targeted keywords), "
            "3) Experience (STAR bullets with metrics), 4) Projects (impact + tech), "
            "5) Education, 6) Links (GitHub/Portfolio). "
        )
        template_msg = f"{job_profile.replace('_',' ').title()} template: {template_url}"
        message_body = f"{guidance}{template_msg}"

        # Try WhatsApp first if configured, then SMS, else log.
        try:
            if self._twilio_client and self.whatsapp_from:
                self._twilio_client.messages.create(
                    body=message_body,
                    from_=self.whatsapp_from,
                    to=f"whatsapp:{phone}" if not phone.startswith('whatsapp:') else phone
                )
                return True
            if self._twilio_client and self.from_number:
                self._twilio_client.messages.create(
                    body=message_body,
                    from_=self.from_number,
                    to=phone
                )
                return True
        except Exception:
            # Fall back to logging
            pass

        # Fallback: log to file in uploads/messages.log
        try:
            os.makedirs('uploads', exist_ok=True)
            with open(os.path.join('uploads', 'messages.log'), 'a') as f:
                f.write(f"TO:{phone}\n{message_body}\n\n")
            return True
        except Exception:
            return False