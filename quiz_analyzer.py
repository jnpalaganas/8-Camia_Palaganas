# Jaelle Elyse Palaganas
# 8-Camia
# November 24, 2026

quizzes = []

print()
for i in range(1, 6):
    quiz_score = int(input(f"Enter Quiz {i} score: "))
    quizzes.append(quiz_score)

original_scores = quizzes

print("\n=============== QUIZ SCORE REPORT ===============")
print(f"Quiz Scores: {quizzes}")
print(f"Number of quizzes: {len(quizzes)}")
print(f"Total score: {sum(quizzes)}")
print(f"Average score: {(sum(quizzes) / len(quizzes)):.2f}")
print(f"Highest score: {max(quizzes)}")
print(f"Lowest score: {min(quizzes)}")
print(f"Ascending: {sorted(quizzes)}")
print(f"Descending: {sorted(quizzes, reverse=True)}")
print(f"Original scores: {original_scores}")