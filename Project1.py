#                                        """"Email sender"""


# go over to our gmail account and setup 2 factor authentication
# generate app password
# create a fucntion to send the email

from email.message import EmailMessage
import ssl
import smtplib

email_sender = "novamaster600@gmail.com"
email_password = "uwcc uxss wcog ioti"  # ⚠️ ISKO IMMEDIATELY CHANGE KARO!

email_receiver = "sagarvishwakarma2993@gmail.com"

subject = "Hey i am vikku "
body = """
Hey sagar I am Nova master I am testing my Email sender project. And you are my part of experement.
Thish is very good project where you send email to another by using python. you must also make this project. If you want to make this project so contact me
"""

em = EmailMessage()

em["From"] = email_sender
em['To'] = email_receiver
em['Subject'] = subject  # ✅ 'S' capital chahiye
em.set_content(body)

context = ssl.create_default_context()

with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context) as smtp:
    smtp.login(email_sender, email_password)
    smtp.sendmail(email_sender, email_receiver, em.as_string())

print("Email sent successfully!")
