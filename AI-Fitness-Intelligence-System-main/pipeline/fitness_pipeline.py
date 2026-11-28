from ml_models.predict_fitness_type import predict_fitness_type
from recommendation.recommendation_engine import recommend_plan
from llm.llm_generator import generate_fitness_advice

def fitness_recommendation_pipeline(user_input:dict):

    fitness_type = predict_fitness_type(user_input)

    goal = user_input['Fitness Goal']
    level = user_input['Level']
    diabetes = user_input['Diabetes']
    hypertension = user_input['Hypertension']

    # Step 3: Get recommendation
    workout_plan, diet_plan, safety_notes = recommend_plan(
        fitness_type,
        goal,
        level,
        diabetes,
        hypertension
    )

    final_response = generate_fitness_advice(
        fitness_type=fitness_type,
        workout_plan=workout_plan,
        diet_plan=diet_plan,
        safety_notes=safety_notes
    )

    return {
        "fitness_type":fitness_type,
        "workout_plan":workout_plan,
        "diet_plan":diet_plan,
        "safety_notes":safety_notes,
        "llm_response":final_response
    }
