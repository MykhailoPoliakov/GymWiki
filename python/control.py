import database

def restart():
    database.seed_data()


if __name__ == "__main__":
    # for exer in database.get_all_muscle_groups():
    #     for row in exer:
    #         print(row)

    database.add_exercise("Push-Up", 1, "Nice exercise")



    