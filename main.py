import math
import json
from pathlib import Path
from dp import find_solution

config_path = Path(__file__).with_name("config.json")

with config_path.open(encoding="utf-8") as file:
    config = json.load(file)

interest_coeff = config["interest_coeff"]
usefulness_coeff = config["usefulness_coeff"]

projects = []

def ask_number(prompt, number_type):
    while True:
        try:
            return number_type(input(prompt).strip())
        except ValueError:
            print("Please enter a valid number :()")

def get_projects():
    available_time = math.floor(ask_number("How much time (hours) do you got?", float)*2)

    while True:
        name = input("Project name (Enter to finish): ").strip()

        if name == "":
            break

        time = math.ceil(ask_number("Time (hours): ", float)*2)

        usefulness = ask_number("Usefulness (1–5): ", int)
        interest = ask_number("Interest (1–5): ", int)

        projects.append({
            "name": name,
            "time": time,
            "usefulness": usefulness,
            "interest": interest,
            "value": interest_coeff*interest + usefulness_coeff*usefulness
        })

    return available_time, projects

available_time,projects = get_projects()
solution = find_solution(available_time,projects)

if not solution:
    print("No avaliable project")
else:
    for i,project in enumerate(solution, start=1):
        print(f"Project {i}: {project['name']}")