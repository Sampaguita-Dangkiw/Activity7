quiz_scores = []

for i in range(1,6):
    scores = int(input(f"Enter Quiz {i} Score: "))
    quiz_scores.append(scores)

print()
print("===== QUIZ SCORE REPORT =====")
print(f"Quiz Scores: {quiz_scores}")
print(f"Number of quizzes: {len(quiz_scores)}")
print(f"Total score: {sum(quiz_scores)}")
print(f"Average score: {sum(quiz_scores)/len(quiz_scores):.2f}")
print(f"Highest score: {max(quiz_scores)}")
print(f"Lowest score: {min(quiz_scores)}")
print(f"Ascending: {sorted(quiz_scores)}")
print(f"Descending: {sorted(quiz_scores, reverse=True)}")
print(f"Original Scores: {quiz_scores}")