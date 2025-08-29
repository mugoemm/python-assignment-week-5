# Parent class: Smartphone
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        # Attributes
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.battery = battery  # in mAh
        self.is_on = False

    # Method to turn on the phone
    def power_on(self):
        self.is_on = True
        print(f"{self.brand} {self.model} is now ON.")

    # Method to turn off the phone
    def power_off(self):
        self.is_on = False
        print(f"{self.brand} {self.model} is now OFF.")

    # Method to display phone info
    def phone_info(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Storage: {self.storage}GB")
        print(f"Battery: {self.battery}mAh")
        print(f"Status: {'ON' if self.is_on else 'OFF'}")


# Child class: GamingPhone (inherits from Smartphone)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system, fps_capable):
        # Call parent constructor
        super().__init__(brand, model, storage, battery)
        # New attributes for GamingPhone
        self.cooling_system = cooling_system
        self.fps_capable = fps_capable  # max FPS for gaming

    # Override phone_info method (polymorphism)
    def phone_info(self):
        super().phone_info()  # call parent method
        print(f"Cooling System: {self.cooling_system}")
        print(f"Max FPS: {self.fps_capable}")

    # New method specific to GamingPhone
    def play_game(self, game_name):
        if self.is_on:
            print(f"Playing {game_name} at {self.fps_capable} FPS!")
        else:
            print("Turn on the phone first!")


# Example usage
my_phone = Smartphone("Samsung", "Galaxy S23", 128, 3900)
my_phone.power_on()
my_phone.phone_info()
print("\n")

gaming_phone = GamingPhone("Asus", "ROG Phone 7", 512, 6000, "Advanced Cooling", 144)
gaming_phone.power_on()
gaming_phone.phone_info()
gaming_phone.play_game("Genshin Impact")

