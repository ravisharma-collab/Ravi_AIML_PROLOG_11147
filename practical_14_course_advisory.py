# Experiment 14: University Course Advisory System
# Recommend elective courses based on student interests.

courses = {
    "Machine Learning": {"ai", "ml", "python", "data"},
    "Natural Language Processing": {"nlp", "text", "ai", "python"},
    "Computer Vision": {"images", "vision", "ai", "python"},
    "Database Systems": {"sql", "data", "storage"},
    "Cloud Computing": {"cloud", "distributed", "containers"},
}


def recommend_electives(interests):
    interest_set = {i.strip().lower() for i in interests}
    ranked = []
    for course, tags in courses.items():
        overlap = len(interest_set & tags)
        if overlap > 0:
            ranked.append((overlap, course))
    ranked.sort(reverse=True)
    return [course for _, course in ranked]


if __name__ == "__main__":
    student_interests = ["AI", "Python", "NLP"]
    print(recommend_electives(student_interests))
