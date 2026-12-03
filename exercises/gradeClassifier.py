
# declared a function 
def grade_classifier(scores):

  # final_score is a list that will hold the scores and their grades
  final_score = []

  # for loop to iterate through the scores 
  for score in scores:

    # if statements to determine the grade
    if score >= 90:
      grade = "A"
    elif score >= 80:
      grade = "B"
    elif score >= 70:
      grade = "C"
    elif score >= 60:
      grade = "D"
    else:
      grade = "F"

    #  append the score and its grade to the final_score list
    final_score.append((score, grade))

  # print the scores and their corresponding grades
  for score, grade in final_score:
    print(f"Your score is {score}.\n Therefore, your grade is {grade}.")

# take the user input and convert it to a list of floats
input_scores = input("Enter your accquired scores separated by space: ")
scores_list = [float(score) for score in input_scores.split()]

# call the function with the scores_list as an argument
grade_classifier(scores_list)