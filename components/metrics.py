def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25:
        return "Healthy"
    if bmi < 30:
        return "Overweight"
    return "Obese"


def calculate_metrics(age, sex, height_cm, weight_kg, activity_level, goal):
    bmi = weight_kg / ((height_cm / 100) ** 2)

    if sex == "Male":
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
    else:
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age - 161

    multipliers = {
        "Sedentary": 1.2,
        "Lightly active": 1.375,
        "Moderately active": 1.55,
        "Very active": 1.725
    }

    tdee = bmr * multipliers[activity_level]

    if goal == "Lose weight":
        calories = tdee - 400
    elif goal == "Gain muscle":
        calories = tdee + 300
    else:
        calories = tdee

    water_ml = weight_kg * 35

    if goal == "Gain muscle":
        protein = weight_kg * 1.6
    elif goal == "Lose weight":
        protein = weight_kg * 1.2
    else:
        protein = weight_kg * 0.9

    if age <= 18:
        sleep = "8–10 hours"
    elif age <= 64:
        sleep = "7–9 hours"
    else:
        sleep = "7–8 hours"

    return {
        "bmi": round(bmi, 1),
        "bmi_category": bmi_category(bmi),
        "bmr": round(bmr),
        "calories": round(calories),
        "water_ml": round(water_ml),
        "protein_g": round(protein),
        "sleep": sleep
    }