
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

def create_fuzzy_system():
    """
    Creates the fuzzy logic control system for crop irrigation.
    """
    # Antecedents (Inputs)
    soil_moisture = ctrl.Antecedent(np.arange(0, 101, 1), 'soil_moisture')
    temperature = ctrl.Antecedent(np.arange(0, 51, 1), 'temperature')
    humidity = ctrl.Antecedent(np.arange(0, 101, 1), 'humidity')

    # Consequent (Output)
    irrigation = ctrl.Consequent(np.arange(0, 101, 1), 'irrigation')

    # Membership Functions for Soil Moisture
    soil_moisture['dry'] = fuzz.trapmf(soil_moisture.universe, [0, 0, 20, 40])
    soil_moisture['moist'] = fuzz.trimf(soil_moisture.universe, [30, 50, 70])
    soil_moisture['wet'] = fuzz.trapmf(soil_moisture.universe, [60, 80, 100, 100])

    # Membership Functions for Temperature
    temperature['cold'] = fuzz.trapmf(temperature.universe, [0, 0, 10, 20])
    temperature['warm'] = fuzz.trimf(temperature.universe, [15, 25, 35])
    temperature['hot'] = fuzz.trapmf(temperature.universe, [30, 40, 50, 50])

    # Membership Functions for Humidity
    humidity['low'] = fuzz.trapmf(humidity.universe, [0, 0, 25, 50])
    humidity['medium'] = fuzz.trimf(humidity.universe, [40, 60, 80])
    humidity['high'] = fuzz.trapmf(humidity.universe, [70, 90, 100, 100])

    # Membership Functions for Irrigation
    irrigation['low'] = fuzz.trapmf(irrigation.universe, [0, 0, 20, 40])
    irrigation['medium'] = fuzz.trimf(irrigation.universe, [30, 50, 70])
    irrigation['high'] = fuzz.trapmf(irrigation.universe, [60, 80, 100, 100])

    # Fuzzy Rules
    rule1 = ctrl.Rule(soil_moisture['dry'] & (temperature['hot'] | temperature['warm']), irrigation['high'])
    rule2 = ctrl.Rule(soil_moisture['moist'] & temperature['hot'], irrigation['high'])
    rule3 = ctrl.Rule(soil_moisture['dry'] & temperature['cold'], irrigation['medium'])
    rule4 = ctrl.Rule(soil_moisture['moist'] & temperature['warm'] & humidity['low'], irrigation['medium'])
    rule5 = ctrl.Rule(soil_moisture['moist'] & temperature['warm'] & humidity['medium'], irrigation['medium'])
    rule6 = ctrl.Rule(soil_moisture['moist'] & temperature['warm'] & humidity['high'], irrigation['low'])
    rule7 = ctrl.Rule(soil_moisture['wet'], irrigation['low'])
    rule8 = ctrl.Rule(humidity['high'], irrigation['low'])
    rule9 = ctrl.Rule(soil_moisture['moist'] & temperature['cold'], irrigation['low'])

    # Control System
    irrigation_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6, rule7, rule8, rule9])
    
    return irrigation_ctrl

if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(description='Fuzzy Logic Irrigation Controller')
    parser.add_argument('--soil-moisture', type=float, required=True, help='Soil moisture (0-100%)')
    parser.add_argument('--temperature', type=float, required=True, help='Temperature (0-50°C)')
    parser.add_argument('--humidity', type=float, required=True, help='Humidity (0-100%)')
    args = parser.parse_args()

    irrigation_system = create_fuzzy_system()
    irrigation_simulation = ctrl.ControlSystemSimulation(irrigation_system)

    irrigation_simulation.input['soil_moisture'] = args.soil_moisture
    irrigation_simulation.input['temperature'] = args.temperature
    irrigation_simulation.input['humidity'] = args.humidity

    # Compute the result
    irrigation_simulation.compute()

    print("Recommended Irrigation Level:", irrigation_simulation.output['irrigation'])
    
    irrigation = next(c for c in irrigation_system.consequents if c.label == 'irrigation')
    irrigation.view(sim=irrigation_simulation)
    import matplotlib.pyplot as plt
    plt.savefig('irrigation_output.png')
    print("Output graph saved to irrigation_output.png")
