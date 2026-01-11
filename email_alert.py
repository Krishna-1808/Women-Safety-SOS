import smtplib
from email.mime.text import MIMEText

def send_email_alert(to_emails, message):
    """
    Send email to single or multiple emails
    """
    from_email = "krishnamehta188@gmail.com"  
    password = "doygcebtcgachsay" 

    msg = MIMEText(message)
    msg['Subject'] = "🚨 SOS ALERT!"
    msg['From'] = from_email 

    
    if isinstance(to_emails, list):
        for email in to_emails:
            msg['To'] = email
            try:
                server = smtplib.SMTP('smtp.gmail.com', 587)
                server.starttls()
                server.login(from_email, password)
                server.send_message(msg)
                server.quit()
            except Exception as e:
                print(f"Error sending to {email}: {e}")
    else:
        msg['To'] = to_emails
        try:
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(from_email, password)
            server.send_message(msg)
            server.quit()
        except Exception as e:
            print(f"Error sending to {to_emails}: {e}")