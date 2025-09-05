"""
Alternative AI QR Code Generator
Author: 
Organization: Biox Systems
Date: 

Description:
------------
This program generates a QR code from a user-provided URL.
The QR code is automatically saved with a unique filename.

Requirements:
-------------
- Python 3.x
- qrcode library
- pillow library
"""

import qrcode
import datetime
import sys

def generate_qr_simple(url: str):
    """Generates and saves a QR code using qrcode.make() method."""

    try:
        # Generate QR code directly
        img = qrcode.make(url)

        # Create unique filename using timestamp
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"qr_code_{timestamp}.png"

        # Save QR code
        img.save(filename)
        print(f"✅ QR Code successfully created: {filename}")

        # Display QR code
        img.show()

    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    print("===  AI QR Code Generator ===")
    user_url = input("Enter a valid URL: ").strip()

    if not user_url:
        print("⚠️ No URL provided. Exiting...")
        sys.exit(1)

    generate_qr_simple(user_url)
