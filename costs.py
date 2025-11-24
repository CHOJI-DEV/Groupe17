class TripCosts:
    """Regroupe tous les coûts d'un voyage."""
    
    def __init__(self, fuel_price, food_per_day, stay_per_night, misc_per_day):
        self.fuel_price = fuel_price
        self.food_per_day = food_per_day
        self.stay_per_night = stay_per_night
        self.misc_per_day = misc_per_day

    def calculate_fuel_cost(self, fuel_needed):
        return fuel_needed * self.fuel_price

    def calculate_food_cost(self, days, people):
        return days * people * self.food_per_day

    def calculate_stay_cost(self, days, people):
        return days * people * self.stay_per_night

    def calculate_misc(self, days, people):
        return days * people * self.misc_per_day