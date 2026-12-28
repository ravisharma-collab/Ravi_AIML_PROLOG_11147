# Experiment 27: Student Exam Performance Prediction


def predict_exam_outcome(attendance_pct, internal_score):
    score = 0.4 * attendance_pct + 1.2 * internal_score
    if attendance_pct < 60 or internal_score < 12:
        return "Fail"
    if score >= 75:
        return "Distinction"
    if score >= 50:
        return "Pass"
    return "Fail"


if __name__ == "__main__":
    print(predict_exam_outcome(88, 40))
    print(predict_exam_outcome(55, 20))
