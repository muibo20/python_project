# import smtplib

# my_email = "mudassar.ibrahim2022@gmail.com"
# password = "wlqa sfbb tcyw lrts"

# connection = smtplib.SMTP("smtp.gmail.com")
# connection.starttls()
# connection.login(user=my_email,password=password)
# connection.sendmail(from_addr=my_email,to_addr="shahabkhanzada999@gmail.com",msg="hello")
# connection.close()

# import smtplib

# # Use environment variables for sensitive data
# my_email = "mudassar.ibrahim2022@gmail.com"
# password = "wlqa sfbb tcyw lrts"  # Replace this with a secure way to access your password

# try:
#     connection = smtplib.SMTP("smtp.gmail.com", 587)  # Specify port 587
#     connection.starttls()  # Secure the connection
#     connection.login(user=my_email, password=password)
    
#     # Format the message with headers
    # subject = "Test Email"
    # body = "Hello, this is a test email."
    # msg = f"Subject: {subject}\n\n{body}"
    
#     connection.sendmail(from_addr=my_email, to_addrs="shahabkhanzada999@gmail.com", msg=msg)
#     print("Email sent successfully.")
# except Exception as e:
#     print(f"An error occurred: {e}")
# finally:
#     connection.quit()  # Always close the connection



# import smtplib
# import datetime as dt
# import random 

# email = "mudassar.ibrahim2022@gmail.com"
# password = "wlqa sfbb tcyw lrts"

# now = dt.datetime.now()
# weekday = now.weekday()
# if weekday == 1:
#   with open("quotes.txt") as quote_file:
#       data = quote_file.readlines()
#       all_quotes = random.choice(data)


#   try:
#     connection = smtplib.SMTP("smtp.gmail.com",587)
#     connection.starttls()
#     connection.login(user=email,password=password)
    
#     subject = "inspirational quotes"
#     body = all_quotes
#     message = f"subject:{subject}\n\n{body}"

#     connection.sendmail(from_addr=email,to_addrs="anasraheem48@gmail.com",msg=message)
#     print("done")
#   except:
#     print("theres some error")
#   finally:
#     connection.close()





import smtplib
import datetime as dt
import random

email = "mudassar.ibrahim2022@gmail.com"
password = "wlqa sfbb tcyw lrts"

now = dt.datetime.now()
weekday = now.weekday()

# Check if today is Tuesday (weekday == 1)
if weekday == 2:
    try:
        # Read quotes from file
        with open("quotes.txt") as quote_file:
            all_quotes = random.choice(quote_file.readlines())

        # Connect to Gmail's SMTP server
        connection = smtplib.SMTP("smtp.gmail.com", 587)
        connection.starttls()
        connection.login(user=email, password=password)

        # Format the email
        subject = "Inspirational Quote for Tuesday"
        body = all_quotes
        message = f"Subject: {subject}\n\n{body}"

        # Send the email
        connection.sendmail(from_addr=email, to_addrs="anasraheem48@gmail.com", msg=message)
        print("Email sent successfully.")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        connection.quit()  # Use quit() to close the connection properly
