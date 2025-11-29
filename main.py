import phonenumbers
from phonenumbers import geocoder, carrier
import folium
from opencage.geocoder import OpenCageGeocode

# Input phone number including country code
number = input("Enter phone number with country code (e.g. +91…): ")
phone = phonenumbers.parse(number)

# Extract metadata
location = geocoder.description_for_number(phone, "en")
service = carrier.name_for_number(phone, "en")
print(f"Location: {location}")
print(f"Service Provider: {service}")

# Geocode to get coordinates
key = "b62d85b466c84df49ccbcc2392f789a2"
geocoder_opencage = OpenCageGeocode(key)
results = geocoder_opencage.geocode(location)

lat = results[0]['geometry']['lat']
lng = results[0]['geometry']['lng']

# Build and save map
m = folium.Map(location=[lat, lng], zoom_start=6)
folium.Marker([lat, lng], popup=location).add_to(m)
m.save("Location.html")
