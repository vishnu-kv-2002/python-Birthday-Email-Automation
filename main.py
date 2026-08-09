import random
import smtplib

import os
from dotenv import load_dotenv

load_dotenv()
email = os.getenv('EMAIL')
password = os.getenv('EMAIL_PASSWORD')

import pandas
import datetime as dt

birth_details = pandas.read_csv('Birthdays.csv')
# print(birth_details)
birth_dict = {(row['month'],row['day']):row.to_dict() for (index,row) in birth_details.iterrows()}
# print(birth_dict)

today = dt.datetime.now()
today_tuple = (today.month, today.day)
# today_tuple = (4, 30)
print(today_tuple)

if today_tuple in birth_dict:
    birthday_person = birth_dict[(today_tuple)]['name']
    file_path = f'./letter_templates/letter_{random.randint(1,3)}.txt'
    with open(file_path) as file:
        content = file.read()
        content = content.replace('[NAME]',birthday_person)
    with smtplib.SMTP('smtp.gmail.com',587) as connection:
        connection.starttls()
        connection.login(email,password)
        connection.sendmail(
            from_addr=email,
            to_addrs=birth_dict[(today_tuple)]['email'],
            msg=f'Subject: Happy BirthDay {birthday_person}\n\n{content}'
        )