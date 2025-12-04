Description:

PhoneLocationMap is a Python tool that geolocates phone numbers, retrieves service provider information, and generates a Google Maps URL to view the location on a map. It also creates an interactive HTML map with the phone number's location.

Requirements:

Python 3.x

Libraries:

phonenumbers

opencage

folium

Install dependencies:

pip install phonenumbers opencage folium

Setup:

Get OpenCage API Key:
Sign up at OpenCage Geocoder
 and replace YOUR_API_KEY in the script.

Replace Phone Number:
Update the number variable with the phone number you want to geolocate (in international format).

How to Run:
python PhoneLocationMap.py


The script will print the location and service provider in the console.

A Google Maps URL will be provided.

An HTML file (PhoneLocationMap.html) will be created, which you can open in your browser.
