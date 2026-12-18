import smtplib
import datetime as dt
import random

MY_EMAIL = "hotm4ilpyth0n@hotmail.com"
MY_PASSWORD = "hotm4ilpython"

weekday = dt.datetime.now().weekday()

if weekday == 4:
    with open("_quotes.txt") as f:
        all_quotes = f.readlines()
        quote = random.choice(all_quotes)
    
    print(quote)
    with smtplib.SMTP("smtp-mail.outlook.com", port=587) as connection:

        connection.starttls()
        connection.login(MY_EMAIL, MY_PASSWORD)
        connection.sendmail(from_addr=MY_EMAIL,
                            to_addrs=MY_EMAIL,
                            msg=f"Subject: Monday Qoute\n\n{quote}"
                        )