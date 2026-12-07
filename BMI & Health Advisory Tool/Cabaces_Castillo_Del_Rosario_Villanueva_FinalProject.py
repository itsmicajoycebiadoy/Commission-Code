# Program Name : BMI & Health Advisory Tool
# Course       : CPET 140 / CPT 111 - Computer Programming I
# Purpose      : Calculate BMI, classify the result, and display general advice.
# Author       : Ryan C. Cabaces, Michael John S. Castillo, Giolo Windley A. Del Rosario, P-Jay E. Villanueva
# Date         : December 9, 2026
# How to run   : python Cabaces_Castillo_Del_Rosario_Villanueva_FinalProject.py


# Input function: get a valid number within the supplied limits.
def get_positive_number(prompt, minimum, maximum):
    """Ask until the user enters a number within the allowed range."""
    # Keep asking until the input passes format and range checks.
    while True:
        answer = input(prompt).strip()
        # Require digits on both sides when a decimal point is used.
        digits = answer.replace(".", "", 1)

        # Reject letters, signs, missing decimal digits, and extra decimal points.
        if (
            not digits.isdecimal()
            or answer.count(".") > 1
            or answer.startswith(".")
            or answer.endswith(".")
        ):
            print("Enter a valid number, such as 65 or 65.5.")
            continue

        # Convert the valid text to a number and check its allowed range.
        number = float(answer)
        if minimum <= number <= maximum:
            return number

        # Explain the allowed range before asking again.
        print(f"Enter a number between {minimum} and {maximum}.")


# Classification function: return the BMI category and general advice.
def classify_bmi(bmi):
    """Return a BMI category and a general health recommendation."""
    # Check BMI from the lowest category to the highest category.
    if bmi < 18.5:
        return (
            "Underweight",
            "Consider discussing your nutrition and health with a healthcare professional.",
        )
    elif bmi < 25:
        return (
            "Healthy weight",
            "Keep up balanced eating habits and regular physical activity.",
        )
    elif bmi < 30:
        return (
            "Overweight",
            "Consider speaking with a healthcare professional about healthy habits.",
        )
    elif bmi < 35:
        return (
            "Obesity Class I",
            "Consider speaking with a healthcare professional about healthy habits.",
        )
    elif bmi < 40:
        return (
            "Obesity Class II",
            "Ask a healthcare professional about personalized health support.",
        )
    elif bmi >= 40:
        return (
            "Obesity Class III",
            "A healthcare professional can help you choose appropriate next steps.",
        )


# Main function: collect measurements, calculate BMI, and show the result.
def main():
    """Get measurements, calculate BMI, and display the result."""
    print("=== BMI & Health Advisory Tool ===")
    print("\nBMI category reference:")
    for bmi_range, category in (
        ("Below 18.5", "Underweight"),
        ("18.5 to below 25", "Healthy weight"),
        ("25 to below 30", "Overweight"),
        ("30 to below 35", "Obesity Class I"),
        ("35 to below 40", "Obesity Class II"),
        ("40 or above", "Obesity Class III"),
    ):
        print(f"{bmi_range:<18} {category}")

    while True:
        # Collect weight and height using their respective limits.
        weight = get_positive_number(
            "Enter your weight in kilograms (1-500): ", 1, 500
        )
        height_cm = get_positive_number(
            "Enter your height in centimeters (50-250): ", 50, 250
        )

        # Convert height to meters, then calculate BMI with the standard formula.
        height_m = height_cm / 100
        bmi = weight / (height_m * height_m)

        # Get the matching category and recommendation for the calculated BMI.
        category, advice = classify_bmi(bmi)

        # Display the result in a clear, separated section.
        print("\n================================")
        print("           YOUR RESULT")
        print("================================")
        print(f"BMI       : {bmi:.1f}")
        print(f"Category  : {category}")
        print("Advice    :")
        print(f"  {advice}")
        print("================================")
        print("Note: BMI is a general screening measure,")
        print("not a medical diagnosis.")

        # Let the user perform another calculation or finish the program.
        while True:
            choice = input(
                "\nWhat would you like to do?\n"
                "1. Enter weight and height again\n"
                "2. Exit\n"
                "Choose 1 or 2: "
            ).strip()
            if choice == "1":
                break
            if choice == "2":
                print("Thank you for using the BMI & Health Advisory Tool.")
                return
            print("Enter 1 to calculate again or 2 to exit.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram stopped.")
