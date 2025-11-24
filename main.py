from vehicle import Vehicle
from trip import Trip
from costs import TripCosts
from budget import BudgetCalculator
from utils import clean_number, Color, clear

clear()

print(Color.HEADER + "===============================================")
print("        STUDENT ROAD TRIP CALCULATOR          ")
print("===============================================" + Color.RESET)

print(Color.BLUE + "\n--- Informations sur le voyage ---" + Color.RESET)
destination = input("Destination du voyage : ")
distance = clean_number(input("Distance totale (km) : "))
days = int(clean_number(input("Durée (jours) : ")))
num_people = int(clean_number(input("Nombre de voyageurs : ")))

print(Color.BLUE + "\n--- Informations sur le véhicule ---" + Color.RESET)
vehicle_model = input("Modèle de voiture : ")
fuel_consumption = clean_number(input("Consommation (L/km) : "))
vehicle = Vehicle(vehicle_model, fuel_consumption)

print(Color.BLUE + "\n--- Coûts du voyage ---" + Color.RESET)
fuel_price = clean_number(input("Prix du litre de carburant (CFA) : "))
food = clean_number(input("Nourriture par jour/personne : "))
stay = clean_number(input("Logement par nuit/personne : "))
misc = clean_number(input("Argent divers par jour/personne : "))
costs = TripCosts(fuel_price, food, stay, misc)

toll = 0
if input("Y a-t-il un péage ? (oui/non) : ").lower() == "oui":
    toll = clean_number(input("Prix du péage : "))

# Création du trip
trip = Trip(destination, distance, days, num_people)

calculator = BudgetCalculator(trip, vehicle, costs, toll)
result = calculator.calculate_total()

clear()
print(Color.GREEN + "================== RÉCAPITULATIF ==================" + Color.RESET)
print(f"Destination : {destination}")
print(f"Véhicule : {vehicle_model}")
print(f"Distance : {distance} km")
print(f"Voyageurs : {num_people}")
print("---------------------------------------------------")
print(f"Carburant nécessaire : {result['fuel_needed']:.2f} L")
print(f"Coût carburant : {result['fuel_cost']:.2f} CFA")
print(f"Nourriture totale : {result['food_cost']:.2f} CFA")
print(f"Logement : {result['stay_cost']:.2f} CFA")
print(f"Divers : {result['misc_cost']:.2f} CFA")
print(f"Péage : {result['toll_cost']:.2f} CFA")
print("---------------------------------------------------")
print(Color.YELLOW + f"💰 COÛT TOTAL : {result['total']:.2f} CFA" + Color.RESET)
print(Color.YELLOW + f"💵 PAR PERSONNE : {result['per_person']:.2f} CFA" + Color.RESET)
print("===================================================")