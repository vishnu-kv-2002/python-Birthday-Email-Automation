# Birthday Email Automation

A Python automation project that automatically sends personalized birthday wishes by email. The program reads birthday information from a CSV file, checks whether someone has a birthday today, randomly selects a birthday letter template, personalizes it with the person's name, and sends the message using Gmail SMTP.

## Features

* Reads birthday information from a CSV file
* Automatically checks the current date
* Finds birthdays matching today's date
* Randomly selects a birthday letter template
* Personalizes the message with the recipient's name
* Sends birthday wishes automatically through email
* Uses environment variables to protect email credentials
* Uses Pandas to process birthday data

## Project Structure

```text
Birthday-Email-Automation/
│
├── main.py
├── Birthdays.csv
├── .env
├── .gitignore
│
├── letter_templates/
│   ├── letter_1.txt
│   ├── letter_2.txt
│   └── letter_3.txt
│
└── README.md
```

## Example `Birthdays.csv`

```csv
name,email,year,month,day
Rahul,rahul@example.com,2002,5,26
Junaid,junaid@example.com,2001,8,15
Abhinav,abhinav@example.com,2002,12,10
```

## Letter Template

The letter templates use `[NAME]` as a placeholder.

Example:

```text
Dear [NAME],

Wishing you a very Happy Birthday!

May your special day be filled with happiness and wonderful memories.

Best wishes!
```

The program automatically replaces `[NAME]` with the birthday person's name.

## How It Works

1. The program loads email credentials from the `.env` file.
2. It reads the birthday information from `Birthdays.csv`.
3. Pandas converts the birthday data into a dictionary.
4. The program gets today's date using the `datetime` module.
5. It creates a `(month, day)` tuple.
6. It checks whether today's date exists in the birthday data.
7. If a birthday is found, the person's name and email are retrieved.
8. A random letter template is selected.
9. `[NAME]` is replaced with the birthday person's name.
10. The personalized message is sent using Gmail SMTP.

## Requirements

* Python 3.x
* Pandas
* python-dotenv
* Gmail account
* Gmail App Password

Install the required packages:

```bash
pip install pandas python-dotenv
```

## Environment Variables

Create a `.env` file in the project directory:

```env
EMAIL=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
```

The program loads these values using:

```python
from dotenv import load_dotenv
import os

load_dotenv()

email = os.getenv("EMAIL")
password = os.getenv("EMAIL_PASSWORD")
```

### Important

**Never upload your `.env` file to GitHub.**

Add it to `.gitignore`:

```text
.env
```

This keeps your email credentials private.

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/yourusername/python-Birthday-Email-Automation.git
```

2. Navigate to the project:

```bash
cd python-Birthday-Email-Automation
```

3. Install dependencies:

```bash
pip install pandas python-dotenv
```

4. Create a `.env` file and add your email credentials.

5. Run the program:

```bash
python main.py
```

## Testing

Normally, the program uses the current date:

```python
today = dt.datetime.now()
today_tuple = (today.month, today.day)
```

For testing, you can temporarily use a fixed date:

```python
today_tuple = (4, 30)
```

After testing, change it back to the current-date version.

## Concepts Used

* Python
* Pandas
* CSV File Handling
* Dictionaries
* Dictionary Comprehension
* `datetime`
* Random Module
* File Handling
* String Replacement
* SMTP
* Gmail TLS
* Email Automation
* Environment Variables
* `python-dotenv`
* Exception-free credential management

## Future Improvements

* Support multiple birthdays on the same day
* Add HTML email templates
* Add more birthday message templates
* Add error handling for missing CSV files
* Add validation for missing environment variables
* Schedule the program to run automatically every day
* Prevent duplicate birthday emails

## Author

Vishnu K V
