"""
Command-Line BMI Calculator (Beginner & Terminal Tier)
Track: Python Programming | Task 2
Oasis Infobyte — SIP
Author: Galla Chandana
"""

import sys

def calculate_bmi(weight_kg, height_m):
    return round(weight_kg / (height_m ** 2), 2)

def classify(bmi):
    if bmi < 18.5:
        return "Underweight", "Consult with a physician or nutritionist to ensure adequate caloric intake."
    elif 18.5 <= bmi <= 24.9:
        return "Normal Weight", "Maintain healthy activity levels and a balanced diet."
    elif 25.0 <= bmi <= 29.9:
        return "Overweight", "Consider moderate daily cardiovascular physical exercise."
    else:
        return "Obese", "Clinical consultation advised for personalized metabolic support."

def run_cli():
    print("=" * 65)
    print("      OASIS INFOBYTE SIP — PYTHON TASK 2: BMI CALCULATOR       ")
    print("                 Developer: Galla Chandana                    ")
    print("=" * 65)

    while True:
        try:
            raw_w = input("\nEnter your body weight in kilograms (kg) [or 'q' to quit]: ").strip()
            if raw_w.lower() in ('q', 'quit', 'exit'):
                print("\nThank you for using the BMI Calculator. Stay healthy!\n")
                break

            weight = float(raw_w)
            if weight <= 0:
                print("Error: Weight must be a positive number.")
                continue

            raw_h = input("Enter your height in meters (m) (e.g., 1.65): ").strip()
            height = float(raw_h)
            if height <= 0:
                print("Error: Height must be a positive number.")
                continue

            bmi = calculate_bmi(weight, height)
            category, advice = classify(bmi)

            print("\n" + "-" * 40)
            print(f"Calculated BMI Score : {bmi}")
            print(f"Health Category      : {category}")
            print(f"Health Advisory      : {advice}")
            print("-" * 40)

        except ValueError:
            print("Invalid input! Please enter numeric values only.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    run_cli()

