class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"

# Derived class
class Smartphone(Device):  
    def __init__(self, brand, model, storage, camera_megapixels):
        super().__init__(brand, model)   # inheritance
        self.storage = storage
        self.camera_megapixels = camera_megapixels

    def take_photo(self):
        return f"Taking a {self.camera_megapixels}MP photo!"

    def install_app(self, app_name):
        return f"Installing {app_name}..."

# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S24", "256GB", 108)
phone2 = Smartphone("Apple", "iPhone 15 Pro", "512GB", 48)

# Using methods
print(phone1.device_info())
print(phone1.take_photo())
print(phone2.install_app("WhatsApp"))
