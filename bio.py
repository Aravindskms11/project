# Biofuel Production and CO2 Reduction Simulation
# Author: Pradeep Kumar U

def calculate_biofuel_yield(feedstock_type, feedstock_mass):
    """
    Calculate biofuel output and energy yield based on feedstock type.
    feedstock_mass: kg
    Returns (biofuel_liters, energy_MJ, CO2_reduction_kg)
    """
    feedstock_data = {
        "corn": {"yield": 0.38, "energy_density": 23.4, "co2_reduction": 2.3},
        "sugarcane": {"yield": 0.65, "energy_density": 27.0, "co2_reduction": 3.1},
        "soybean": {"yield": 0.22, "energy_density": 37.0, "co2_reduction": 1.9},
        "algae": {"yield": 0.80, "energy_density": 33.0, "co2_reduction": 4.2},
        "waste_oil": {"yield": 0.90, "energy_density": 36.0, "co2_reduction": 4.0}
    }

    if feedstock_type not in feedstock_data:
        raise ValueError("Invalid feedstock type!")

    data = feedstock_data[feedstock_type]
    
    biofuel_liters = feedstock_mass * data["yield"]
    energy_output = biofuel_liters * data["energy_density"]  # in MJ
    co2_saved = biofuel_liters * data["co2_reduction"]  # in kg

    return biofuel_liters, energy_output, co2_saved


def main():
    print("🌱 Biofuel Production Simulator 🌱")
    print("----------------------------------")
    print("Available feedstocks: corn, sugarcane, soybean, algae, waste_oil")

    feedstock = input("Enter feedstock type: ").lower()
    mass = float(input("Enter feedstock mass (kg): "))

    try:
        biofuel, energy, co2 = calculate_biofuel_yield(feedstock, mass)
        print("\n--- Simulation Result ---")
        print(f"Feedstock Type       : {feedstock.capitalize()}")
        print(f"Feedstock Input      : {mass:.2f} kg")
        print(f"Biofuel Produced     : {biofuel:.2f} liters")
        print(f"Energy Yield         : {energy:.2f} MJ")
        print(f"CO2 Reduction        : {co2:.2f} kg")
        print("-----------------------------")
    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
