import random
import time

# Stored User Credentials
USERNAME = "admin"
PASSWORD = "admin123"

print("===== Secure Login System with OTP =====")

# Login Attempts
for attempt in range(3):
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    if username == USERNAME and password == PASSWORD:
        print("\nLogin Successful!")

        # Generate 6-digit OTP
        otp = random.randint(100000, 999999)

        print(f"\nYour OTP is: {otp}")
        print("OTP is valid for 30 seconds.")

        start_time = time.time()

        user_otp = input("Enter OTP: ")

        # Check OTP Expiry
        if time.time() - start_time > 30:
            print("OTP Expired!")
        elif user_otp == str(otp):
            print("\nOTP Verified Successfully!")
            print("Access Granted.")
        else:
            print("\nInvalid OTP!")

        break

    else:
        print("\nInvalid Username or Password!")
        print(f"Attempts Left: {2 - attempt}")

else:
    print("\nToo Many Failed Attempts!")
    print("Account Temporarily Locked.")
