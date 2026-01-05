#!/usr/bin/python

import os, sys, re, glob

import smtplib
import time
import imaplib
import email

ORG_EMAIL   = "@gmail.com"
FROM_EMAIL  = "letshaveanadventure" + ORG_EMAIL
FROM_PWD    = "4ster1sk1!@#gma"
SMTP_SERVER = "imap.gmail.com"
SMTP_PORT   = 993

mail = imaplib.IMAP4_SSL(SMTP_SERVER)
mail.login(FROM_EMAIL,FROM_PWD)

mail.select('inbox')

type, data = mail.search(None, 'ALL')
mail_ids = data[0]
id_list = mail_ids.split()

first_email_id = int(id_list[0])
latest_email_id = int(id_list[-1])

def read_email_from_gmail():

    for i in range(latest_email_id, first_email_id, -1):
        # typ, dat = mail.fetch(i, '(RFC822)') # goofing up
        I = bytes(str(i), 'utf-8')
        typ, dat = mail.fetch(I, '(RFC822)')

        for response_part in dat:
            if isinstance(response_part, tuple):
                msg = email.message_from_bytes(response_part[1])
                email_subject = msg['subject']
                email_from = msg['from']
                print('From : ' + email_from + '\n')
                print('Subject : ' + email_subject + '\n')

