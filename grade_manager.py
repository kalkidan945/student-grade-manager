# ==========================================
# Student Grade Management System
# Developed by: Kalkidan Tsehaye
# Purpose: Academic tracking and GPA calculation
# ==========================================

import datetime

def calculate_gpa(score):
    """Logic to convert numerical score to letter grade"""
    if score >= 90: return 'A'
    elif score >= 80: return 'B'
    elif score >= 75: return 'C+'
    elif score >= 70: return 'C'
    elif score >= 60: return 'D'
    else: return 'F'

def save_record(name, score, grade):
    """Saves the result to a permanent text file"""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    record = f"[{timestamp}] Name: {name} | Score: {score} | Grade: {grade}\n"
    
    with open("student_records.txt", "a") as file:
        file.write(record)
    print(f"\n✅ Record for {name} saved successfully to student_records.txt")

def main():
    print("--- Dire Dawa University | Student Manager ---")
    
    try:
        name = input("Enter Student Full Name: ").strip()
        if not name:
            print("Error: Name cannot be empty.")
            return

        score = float(input(f"Enter {name}'s Score (0-100): "))
        
        if 0 <= score <= 100:
            grade = calculate_gpa(score)
            print(f"\nFinal Result -> Name: {name} | Grade: {grade}")
            
            # Save the work
            save_record(name, score, grade)
        else:
            print("Error: Score must be between 0 and 100.")

    except ValueError:
        print("Invalid input! Please enter a numerical value for the score.")

if __name__ == "__main__":
    main()