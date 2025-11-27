# STUDENT GRADER SYSTEM
# This program calculates grades for students based on their scores

# Function to calculate grade from score
def calculate_grade(score):
    """Convert numerical score to letter grade"""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

# Function to calculate average of scores
def calculate_average(scores):
    """Calculate average of a list of scores"""
    return sum(scores) / len(scores)

# Main program
def main():
    print("=== STUDENT GRADER SYSTEM ===")
    
    # Dictionary to store student data
    # Format: {name: [score1, score2, score3]}
    students = {}
    
    while True:
        print("\n1. Add Student")
        print("2. View All Grades")
        print("3. Calculate Class Average")
        print("4. Exit")
        
        choice = input("Choose option (1-4): ")
        
        # ADD STUDENT
        if choice == "1":
            name = input("Enter student name: ")
            
            # Get 3 scores from user
            scores = []
            for i in range(3):
                while True:
                    try:
                        score = float(input(f"Enter score {i+1} (0-100): "))
                        if 0 <= score <= 100:
                            scores.append(score)
                            break
                        else:
                            print("Score must be between 0-100!")
                    except:
                        print("Please enter a valid number!")
            
            # Store student data
            students[name] = scores
            print(f"Student {name} added successfully!")
        
        # VIEW ALL GRADES
        elif choice == "2":
            if not students:
                print("No students added yet!")
                continue
                
            print("\n=== ALL STUDENT GRADES ===")
            for name, scores in students.items():
                average = calculate_average(scores)
                grade = calculate_grade(average)
                print(f"{name}: Scores {scores} | Average: {average:.1f} | Grade: {grade}")
        
        # CLASS AVERAGE
        elif choice == "3":
            if not students:
                print("No students added yet!")
                continue
                
            # Collect all scores from all students
            all_scores = []
            for scores in students.values():
                all_scores.extend(scores)
            
            class_avg = calculate_average(all_scores)
            class_grade = calculate_grade(class_avg)
            print(f"\nClass Statistics:")
            print(f"Total Students: {len(students)}")
            print(f"Class Average: {class_avg:.1f}")
            print(f"Class Grade: {class_grade}")
        
        # EXIT PROGRAM
        elif choice == "4":
            print("Goodbye!")
            break
        
        # INVALID CHOICE
        else:
            print("Please choose 1-4!")

# Run the program
if __name__ == "__main__":
    main()