
import os
import csv
import smtplib

from email.message import EmailMessage

def send_job_alert():

    sender = os.environ.get("GMAIL_ADDRESS")
    password = os.environ.get("GMAIL_APP_PASSWORD")

    if not sender or not password:
        raise ValueError("Gmail credentials are missing.")

    jobs = []

    with open("filtered_jobs.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for job in reader:
            if job.get("title"):
                jobs.append(job)

    if not jobs:
        print("No matching jobs found. No email sent.")
        return

    message = EmailMessage()

    message["Subject"] = (
        f"Found {len(jobs)} Fresher Jobs in India!"
    )
    message["From"] = sender
    message["To"] = sender

    body = "Your job assistant found these jobs:\n\n"

    for index, job in enumerate(jobs, start=1):

        body += f"{index}. {job.get('title', '')}\n"
        body += f"Company: {job.get('company', '')}\n"
        body += f"Location: {job.get('city', '')}, "
        body += f"{job.get('state', '')}\n"
        body += f"Apply: {job.get('apply_url', '')}\n\n"

    message.set_content(body)

    with smtplib.SMTP_SSL(
        "smtp.gmail.com", 465
    ) as server:

        server.login(sender, password)
        server.send_message(message)

    print("Job alert successfully sent to Gmail!")

if __name__ == "__main__":
    send_job_alert()
