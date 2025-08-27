# Class representing a Smartphone
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = battery

    def make_call(self, number):
        return f"Calling {number} from {self.model}..."

    def charge(self, amount):
        self.battery += amount
        if self.battery > 100:
            self.battery = 100
        return f"{self.model} charged. Battery at {self.battery}%."

    def install_app(self, app_name):
        return f"Installing {app_name} on {self.model}..."

    def phone_info(self):
        return f"{self.brand} {self.model} | Storage: {self.storage}GB | Battery: {self.battery}%"

# Example usage
phone1 = Smartphone("Apple", "iPhone 15", 256, 80)
phone2 = Smartphone("Samsung", "Galaxy S24", 512, 50)

print(phone1.phone_info())
print(phone1.make_call("+254712345678"))
print(phone1.charge(15))
print(phone1.install_app("WhatsApp"))

print("\n" + phone2.phone_info())
print(phone2.make_call("+254798765432"))
print(phone2.charge(60))
print(phone2.install_app("Spotify"))
