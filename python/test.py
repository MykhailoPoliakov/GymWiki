from database import *

def print_info():
    groups = get_muscle_groups()
    for i in groups:
        print(i[1])

def add_all_muscle_groups():
    muscle_groups: tuple = (
        # Push
        "Chest", "Triceps", "Shoulders", 
        # Pull
        "Upper Back", "Traps", "Forearms", "Biceps", 
        # Legs
        "Calves", "Hamstrings", "Quads", "Glutes",
        # Core
        "Abs", "Lower Back", 
    )

    for muscle in muscle_groups:
        add_muscle_group( muscle )


if __name__ == "__main__":

    print_info()


    