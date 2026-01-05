#!/usr/bin/env python3

__all__ = (
    'send_email',
)

import os
import re
import sys
import ssl
import imaplib
import smtplib
import argparse
import email.mime.text
import email.mime.multipart

# default address to send from
FROM_EMAIL = 'atomicmessagequeue@gmail.com'
FROM_PASS  = 'thisisjustarelay'

def send_email(file_or_string=None, subject=None, to_emails=None, from_email=None, from_pass=None):

    # check from_email and from_pass
    if from_email is None:
        assert from_pass is None
        from_email, from_pass = FROM_EMAIL, FROM_PASS
    elif from_pass is None:
        assert from_email is None
        from_email, from_pass = FROM_EMAIL, FROM_PASS
    else:
        assert from_email is not None and from_pass is not None

    # check to_emails
    if to_emails is None:
        raise ValueError(f"Must specify a string or list `to_emails` of email addresses where the file should be sent.")
    elif isinstance(to_emails, str):
        to_email = to_emails
    elif isinstance(to_emails, (list, tuple)):
        to_email = ', '.join(to_emails)
    else:
        raise TypeError(f"Unrecognized type for `to_emails`:", to_emails, type(to_emails))

    # check file_or_string
    if file_or_string is None:
        raise ValueError(f"Must specify email content using argument `file_or_string`.")

    elif os.path.isfile(file_or_string):
        filepath = file_or_string
        if subject is None:
            subject = os.path.basename(filepath)
        email_description = filepath
        body = open(filepath, 'r').read()
        del filepath

    elif isinstance(file_or_string, str):
        body = file_or_string
        email_description = file_or_string[:20] + '...'
    else:
        raise TypeError(f"Unrecognized type for `file_or_string`:", file_or_string, type(file_or_string))

    # create a secure SSL context
    context = ssl.create_default_context()

    message = build_email(subject, body, to_email, from_email)

    # try to log in to server and send email
    try:

        server = smtplib.SMTP('smtp.gmail.com', 587) # port for starttls
        server.ehlo() # Can be omitted
        server.starttls(context=context) # Secure the connection
        server.ehlo() # Can be omitted
        server.login(from_email, from_pass)

        print(f"Sending email")
        print(f" * From: {from_email}")
        print(f" * To: {to_email}")
        print(f" * Description: {email_description}")

        server.sendmail(from_email, to_email, message.as_string())

    except Exception as e:
        print(e)

    finally:
        server.quit() 


def build_email(subject, body, to_email, from_email):

    message = email.mime.multipart.MIMEMultipart("alternative")
    message["Subject"] = subject
    message["From"] = from_email
    message["To"] = to_email

    # Create the plain-text and HTML version of your message
    text = body

    html_body = re.sub('\n', '<br>', body)

    html = f"""\
    <html>
      <body>
        <p>
          {html_body}
        </p>
      </body>
    </html>
    """

    # Turn these into plain/html MIMEText objects
    part1 = email.mime.text.MIMEText(text, "plain")
    part2 = email.mime.text.MIMEText(html, "html")

    # Add HTML/plain-text parts to MIMEMultipart message
    # The email client will try to render the last part first
    message.attach(part1)
    message.attach(part2)

    return message


if __name__ == '__main__':

    parser = argparse.ArgumentParser()
    parser.add_argument(
        "file_or_string",
        help = "Email body."
    )

    parser.add_argument(
        "-s",
        "--subject",
        type = str,
        help = "Email subject."
    )

    parser.add_argument(
        "-t",
        "--to-emails",
        type = str,
        help = "Addresses to send email to."
    )

    parser.add_argument(
        "-f",
        "--from-email",
        type = str,
        default = FROM_EMAIL,
        help = "Addresses to send email from."
    )

    parser.add_argument(
        "-p",
        "--from-pass",
        type = str,
        default = FROM_PASS,
        help = "Addresses to send email from."
    )

    config = parser.parse_args()

    send_email(
        file_or_string  = config.file_or_string,
        subject         = config.subject,
        to_emails       = config.to_emails,
        from_email      = config.from_email,
        from_pass       = config.from_pass,
    )

