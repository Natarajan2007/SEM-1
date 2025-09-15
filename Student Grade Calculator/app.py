# Student Grade Calculator
# Let me start by making a function to calculate grades

def calculate_grade(percentage):
    # Simple grading system
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A" 
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"

def add_student():
    print("\n--- Add New Student ---")
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")
    
    # Let me get the marks - but I need to validate them properly
    marks = []
    num_subjects = int(input("How many subjects? "))
    
    # For each subject, I'll keep asking until they give valid marks
    for i in range(num_subjects):
        while True:  # This will keep looping until we get valid input
            try:
                mark = float(input(f"Enter marks for subject {i+1}: "))
                # Now check if the mark is between 0 and 100
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break  # Good mark, let's move to next subject
                else:
                    # Oops, invalid mark - tell them
                    print("❌ Invalid mark! Please enter marks between 0-100")
            except ValueError:
                # They didn't enter a number at all
                print("❌ Invalid input! Please enter a number")
    
    # Now let me calculate everything
    total_marks = sum(marks)
    max_marks = len(marks) * 100
    percentage = (total_marks / max_marks) * 100
    grade = calculate_grade(percentage)
    
    # Show the results
    print(f"\n--- Results for {name} ---")
    print(f"Total Marks: {total_marks}")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")
    
    # Save it to file
    save_to_file(roll_no, name, total_marks, percentage, grade)

def save_to_file(roll_no, name, total, percentage, grade):
    # Just append to a text file - simple and works
    with open('grades.txt', 'a') as file:
        file.write(f"Roll: {roll_no}, Name: {name}, Total: {total}, Percentage: {percentage:.2f}%, Grade: {grade}\n")
    print("✓ Results saved to grades.txt")

def display_all_results():
    print("\n--- All Student Results ---")
    
    # Try to read the file, if it doesn't exist, tell them
    try:
        with open('grades.txt', 'r') as file:
            content = file.read()
            if content:
                print(content)
            else:
                print("No results found!")
    except FileNotFoundError:
        print("No results file found. Add some students first!")

# Main function to run everything
def main():
    print("Welcome to Student Grade Calculator!")
    
    while True:
        # Simple menu
        print("\n1. Add Student")
        print("2. View Results") 
        print("3. Exit")
        
        choice = input("Choose option (1-3): ")
        
        if choice == '1':
            add_student()
        elif choice == '2':
            display_all_results()
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

# Run it
main()
