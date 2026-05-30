import pyfiglet
fpni = pyfiglet.figlet_format("FPNI")
print(fpni)
print("Find Phone Number Info")
print("Created by - Kartik Panchal ")
import phonenumbers
from phonenumbers import geocoder
from phonenumbers import carrier
enter_phone_number = input("Enter Target Phone Number With Country Code :")
phonenumbers = phonenumbers.parse(enter_phone_number)
print("Country:", geocoder.description_for_number(phonenumbers , "en"))
print("Company:", carrier.name_for_number(phonenumbers,"en"))

# library Notes:
# 1.geocoder phone number ka region location btata hai!
# 2.career Sim operator Company btata hai!

