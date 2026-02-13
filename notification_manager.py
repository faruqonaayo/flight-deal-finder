import os
from twilio.rest import Client

account_sid = os.environ["TWILIO_ACCOUNT_SID"]
auth_token = os.environ["TWILIO_AUTH_TOKEN"]

class NotificationManager:
    def __init__(self):
        self.client = Client(account_sid, auth_token)

    def send_notification(self, message):
        """
        Send a message to user using twilio if there is a nice flight deal
        :param message: the structure of message to send to user
        :return:
        """
        message = self.client.messages.create(
            body={message},
            from_="+13613263214",
            to=os.getenv("my_number"),
        )

        print(message.body)
