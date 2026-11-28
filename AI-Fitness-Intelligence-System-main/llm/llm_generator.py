from transformers import pipeline
from dotenv import load_dotenv
import os
import logging

logging.getLogger("transformers").setLevel(logging.ERROR)

load_dotenv()

HF_TOKEN = os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN")

if HF_TOKEN is None:
    raise ValueError("HuggingFace token not found. Check .env file")

generator = pipeline(
    task="text2text-generation",
    model="google/flan-t5-base",
    token=HF_TOKEN
)

def generate_fitness_advice(
    fitness_type,
    workout_plan,
    diet_plan,
    safety_notes
):

    workout_text = ", ".join(workout_plan)
    diet_text = ", ".join(diet_plan)
    safety_text = ", ".join(safety_notes)

#     prompt = f"""
# You are an expert fitness coach generating personalized advice.

# Your task is to create a final recommendation paragraph for a user.

# You must:
# - Base your advice strictly on the given fitness type, workout plan, diet plan, and safety notes.
# - Do not explain what a workout plan or diet plan is.
# - Do not give general theory.
# - Do not ask questions.
# - Do not create new exercises or diet items.
# - Write only one professional, motivating paragraph.
# - Focus on what the user should concentrate on to improve their fitness.

# User Information:
# Fitness Type: {fitness_type}
# Workout Plan: {workout_text}
# Diet Plan: {diet_text}
# Safety Notes: {safety_text}

# Final Personalized Recommendation:
# """
    prompt = f"""
You are generating a final personalized fitness recommendation.

Write ONLY one practical paragraph.

Requirements:
- Give direct guidance to the user.
- Focus on what the user should actively do.
- Use the provided workout, diet, safety notes, and fitness type.
- Do NOT explain general fitness concepts.
- Do NOT define workout or diet.
- Do NOT give theory.
- Do NOT ask questions.
- Do NOT add new exercises or food items.

User Data:
Fitness Type: {fitness_type}
Workout Plan: {workout_text}
Diet Plan: {diet_text}
Safety Notes: {safety_text}

Personalized Recommendation:
"""



    response = generator(
        prompt,
        max_new_tokens=180,
        temperature=0.3,
        do_sample=True
    )

    return response[0]["generated_text"].split("Output:")[-1].strip()
