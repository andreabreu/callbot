import os
from twilio.rest import Client

TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")
TARGET_PHONE_NUMBER = os.getenv("TARGET_PHONE_NUMBER")

client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)

def start_call(to_number: str = None, twiml_url: str = None):
    """
    Inicia uma chamada usando o Twilio.
    :param to_number: Número de destino (default: TARGET_PHONE_NUMBER)
    :param twiml_url: URL pública que retorna o TwiML de resposta
    """
    to = to_number or TARGET_PHONE_NUMBER
    if not to:
        raise ValueError("Número de destino não configurado.")
    if not twiml_url:
        raise ValueError("URL do TwiML não informada.")
    call = client.calls.create(
        to=to,
        from_=TWILIO_PHONE_NUMBER,
        url=twiml_url
    )
    return call.sid 