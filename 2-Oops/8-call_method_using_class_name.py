class Notification:
    def send(self):
        print("Sending notification")

class Email(Notification):
    def send(self):
        Notification.send(self)
        print("Sending email")

obj = Email()
obj.send()

"""
Calling Parent Method Using Class Name

Agar child method ko override karte hue parent ka method bhi execute karna hai:
Notification.send(self) → Direct parent method call.

"""