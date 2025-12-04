import phonenumbers
from phonenumbers import geocoder, carrier
from opencage.geocoder import OpenCageGeocode
import folium

# Your phone number
from myphone import number

# Parse the phone number
pepnumber = phonenumbers.parse(number)

# Get the location (e.g., country, region) based on the phone number
location = geocoder.description_for_number(pepnumber, "en")
print("Location from phonenumbers:", location)

# Get the service provider name
service_pro = phonenumbers.parse(number)
print("Service Provider:", carrier.name_for_number(service_pro, "en"))

# OpenCage API key (you need to replace this with your own key)
key = 'c0ed8cfec9a94cadbed170f82f9ce3eb'
geocoder = OpenCageGeocode(key)

# Geocode the location from phonenumbers
query = str(location)
results = geocoder.geocode(query)

# Check if results are found
if results:
    lat = results[0]['geometry']['lat']
    lng = results[0]['geometry']['lng']
    print(f"Latitude: {lat}, Longitude: {lng}")
    
    # Create the Google Maps URL
    google_maps_url = f"https://www.google.com/maps?q={lat},{lng}"
    print("Click the link to view the location on Google Maps:", google_maps_url)
    
    # Create the map using folium
    my_map = folium.Map(location=[lat, lng], zoom_start=9)
    folium.Marker([lat, lng], popup=location).add_to(my_map)
    
    # Save the map as an HTML file
    my_map.save("PhoneLocationMap.html")
    print("Map saved as PhoneLocationMap.html")
else:
    print("Location not found.")
