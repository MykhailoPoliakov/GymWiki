from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import database

app = FastAPI()

app.mount("/static", StaticFiles(directory="../static"), name="static")
templates = Jinja2Templates(directory="../templates")

database.create_tables()
database.seed_data()

# main page (works)
@app.get("/")
def home(request: Request):
    all_groups = database.get_all_muscle_groups()

    push = ["Chest", "Shoulders", "Triceps"]
    pull = ["Back", "Biceps", "Forearms"]
    legs = ["Quads", "Hamstrings", "Glutes", "Calves"]
    core = ["Abs", "Obliques", "Lower Back"]

    def filter_groups(names):
        return [g for g in all_groups if g["name"] in names]

    return templates.TemplateResponse("index.html", {
        "request": request,
        "push_groups": filter_groups(push),
        "pull_groups": filter_groups(pull),
        "leg_groups":  filter_groups(legs),
        "core_groups": filter_groups(core),
    })


# muscle group page
@app.get("/muscle/{name}")
def muscle_group(request: Request, name: str):
    all_exercises = database.get_exercises_by_group(name)
    
    return templates.TemplateResponse("muscle_group.html", {
        "request": request,
        "muscle_group": name,
        "exercises": all_exercises,
    })



@app.get("/muscle/{group}/{exercise_name}")
def exercise_page(request: Request, group: str, exercise_name: str):
    exercise = database.get_exercise_by_name(exercise_name)

    if not exercise:
        return templates.TemplateResponse("404.html", {"request": request})

    comments = database.get_comments(exercise["id"])
    likes = database.get_likes_count(exercise["id"])

    return templates.TemplateResponse("exercise.html", {
        "request": request,
        "exercise": exercise,
        "comments": comments,
        "likes": likes,
        "group": group,
    })


# admin page
@app.get("/admin")
def admin(request: Request):
    pass

