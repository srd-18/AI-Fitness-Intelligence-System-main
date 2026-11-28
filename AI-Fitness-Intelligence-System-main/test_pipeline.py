from pipeline.fitness_pipeline import fitness_recommendation_pipeline

sample_user = {
    'Sex': 'Male',
    'Age': 28,
    'Height': 172,
    'Weight': 75,
    'Hypertension': 'No',
    'Diabetes': 'No',
    'BMI': 25.4,
    'Level': 'Overweight',
    'Fitness Goal': 'Weight Loss'
}

output = fitness_recommendation_pipeline(sample_user)

print("\nPredicted Fitness Type:", output["fitness_type"])
print("\nWorkout Plan:", output["workout_plan"])
print("\nDiet Plan:", output["diet_plan"])
print("\nSafety Notes:", output["safety_notes"])
print("\nFinal LLM Recommendation:\n")
print(output["llm_response"])
