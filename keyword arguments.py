
def send_email(to, subject, body):
    print(f"This is the mail to {to}.The subject is about {subject}.And the body {body}.")
send_email(subject="Nothing just chumma",to="Sreeja",body="Be Happy")

def create_profile(username, email, age):
    print(f"username:{username}")
    print(f"email:{email}")
    print(f"age:{age}")
create_profile(username="reshe",email="reshe@gmail.com",age=20)

def book_ticket(name,fr,to,ticket):
    print(f"name:{name}")
    print(f"travelling from {fr} to {to}")
    print(f"No.of tickets are {ticket}")
book_ticket(name="Alice",fr="Delhi",to="Mumbai",ticket=2)