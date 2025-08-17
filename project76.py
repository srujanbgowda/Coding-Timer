import time

def coding_timer():
    print("===Coding Timer====")
    problem_name = ("Enter a problem name:")
    difficulty = input("Enter difficulty (Easy/Medium/Hard):")

    input("Press Enter to START the timer...")
    start_time = time.time()
    input("Press Enter to STOP the timer..")
    end_time = time.time()

    total_time = end_time - start_time
    minutes = int(total_time//60)

    seconds = int(total_time%60)
    
    print("\n--- Session Summary---")

    print(f"Problem:{problem_name}")

    print(f"Difficulty: {difficulty}")
    print(f"Time Taken: {minutes} minutes {seconds} seconds")

if  __name__ == "__main__":
    coding_timer()
