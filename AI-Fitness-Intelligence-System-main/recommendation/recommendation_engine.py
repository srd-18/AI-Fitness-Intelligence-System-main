def recommend_plan(fitness_type, goal, level, diabetes, hypertension):

    # Normalize fitness_type
    if "Cardio" in fitness_type:
        fitness_type = "Cardio"
    elif "Muscular" in fitness_type or "Strength" in fitness_type:
        fitness_type = "Strength"
    elif "Flexibility" in fitness_type:
        fitness_type = "Flexibility"

    recommendations = {

        "Cardio": {
            "Weight Loss": {
                "Overweight": {
                    "workout": [
                        "Brisk walking – 40 min",
                        "Cycling – 30 min",
                        "Light jogging – 15 min"
                    ],
                    "diet": [
                        "Low calorie meals",
                        "High fiber food",
                        "Avoid fried food"
                    ]
                },
                "Obese": {
                    "workout": [
                        "Slow walking – 30 min",
                        "Chair exercises",
                        "Stretching"
                    ],
                    "diet": [
                        "Very low sugar intake",
                        "Portion control",
                        "High protein + vegetables"
                    ]
                }
            }
        },

        "Strength": {
            "Muscle Gain": {
                "Underweight": {
                    "workout": [
                        "Bodyweight squats",
                        "Push-ups",
                        "Resistance band training"
                    ],
                    "diet": [
                        "High protein diet",
                        "Healthy fats",
                        "More calories"
                    ]
                },
                "Normal": {
                    "workout": [
                        "Weight training",
                        "Compound exercises",
                        "Core workouts"
                    ],
                    "diet": [
                        "Balanced diet",
                        "Protein-rich food",
                        "Complex carbs"
                    ]
                }
            }
        },

        "Flexibility": {
            "Maintain Fitness": {
                "Normal": {
                    "workout": [
                        "Yoga",
                        "Stretching",
                        "Mobility drills"
                    ],
                    "diet": [
                        "Balanced meals",
                        "Hydration",
                        "Light foods"
                    ]
                }
            }
        }
    }

    # Get plan safely
    plan = recommendations.get(fitness_type, {}) \
                          .get(goal, {}) \
                          .get(level, {})

    workout_plan = plan.get("workout", [])
    diet_plan = plan.get("diet", [])

    # Safety rules
    safety_notes = []

    if diabetes == "Yes":
        safety_notes.append("Avoid sugar and refined carbs")
        safety_notes.append("Monitor glucose levels")

    if hypertension == "Yes":
        safety_notes.append("Avoid heavy lifting")
        safety_notes.append("Focus on slow cardio")

    if not workout_plan:
        workout_plan = ["General fitness training"]
        diet_plan = ["Balanced healthy diet"]
        safety_notes.append("Consult a fitness professional")

    # IMPORTANT: return 3 values (NOT dictionary)
    return workout_plan, diet_plan, safety_notes
