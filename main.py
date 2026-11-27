from datetime import datetime
import pandas
import random
import smtplib
import os

MY_EMAIL = os.environ.get("MY_EMAIL")
MY_PASSWORD = os.environ.get("MY_PASSWORD")

now = dt.datetime.now()
weekday = now.weekday()

if weekday == 0:
    with open("quotes.txt") as quotes:
        quotes_list = quotes.readlines()
        quote = choice(quotes_list)
    with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.starttls()
        connection.login(user=EMAIL, password=PASSWORD)
        connection.sendmail(from_addr=EMAIL,
                            to_addrs="strawhat.thomas1989@gmail.com",
                            msg=f"Subject: Motivational Quote of the Week\n\n{quote}")
