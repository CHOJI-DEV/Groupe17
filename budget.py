class BudgetCalculator:
    """Fait tous les calculs du budget total."""

    def __init__(self, trip, vehicle, costs, toll_road_cost=0):
        self.trip = trip
        self.vehicle = vehicle
        self.costs = costs
        self.toll = toll_road_cost

    def calculate_total(self):
        fuel_needed = self.vehicle.fuel_needed(self.trip.distance)
        fuel_cost = self.costs.calculate_fuel_cost(fuel_needed)

        food_cost = self.costs.calculate_food_cost(self.trip.days, self.trip.num_people)
        stay_cost = self.costs.calculate_stay_cost(self.trip.days, self.trip.num_people)
        misc_cost = self.costs.calculate_misc(self.trip.days, self.trip.num_people)

        total = fuel_cost + food_cost + stay_cost + misc_cost + self.toll

        return {
            "fuel_needed": fuel_needed,
            "fuel_cost": fuel_cost,
            "food_cost": food_cost,
            "stay_cost": stay_cost,
            "misc_cost": misc_cost,
            "toll_cost": self.toll,
            "total": total,
            "per_person": total / self.trip.num_people
        }