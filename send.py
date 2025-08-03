from twilio.rest import Client
account_sid = 'ACbf7efb715b88ebb3e1bec8766d19da70'
auth_token = 'ec7d1969ce30fa583d1402d552779691'
client = Client(account_sid, auth_token)
def sendSms():
    message = client.messages.create(
    from_='+17076575381',
    body='Alert ',
    to='+916374576277'
    )

    print(message.sid)
