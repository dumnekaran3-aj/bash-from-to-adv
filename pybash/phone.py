import phonenumbers
from phonenumbers import geocoder, carrier, timezone

number = input("Enter phone number with country code: ")

try:
    phone = phonenumbers.parse(number, None)

    print("\n--- PHONE NUMBER INFO ---")

    print("Valid:",
          phonenumbers.is_valid_number(phone))

    print("Possible:",
          phonenumbers.is_possible_number(phone))

    print("Country:",
          geocoder.country_name_for_number(phone, "en"))

    print("Region:",
          geocoder.description_for_number(phone, "en"))

    print("Carrier:",
          carrier.name_for_number(phone, "en"))

    print("Timezone:",
          timezone.time_zones_for_number(phone))

    print("International:",
          phonenumbers.format_number(
              phone,
              phonenumbers.PhoneNumberFormat.INTERNATIONAL
          ))

except Exception as e:
    print("Error:", e)

