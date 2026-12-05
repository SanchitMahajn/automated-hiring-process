# Send an automated, scheduled WhatsApp message to the hired candidate.
# Set the recipient first (international format), e.g.:
#   export WHATSAPP_PHONE="+15551234567"

import os
import pywhatkit

phone = os.environ["WHATSAPP_PHONE"]
pywhatkit.sendwhatmsg(phone, "Congratulations, you're hired!", 9, 0)
