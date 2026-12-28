# Experiment 17: Legal Eligibility Checker


def check_eligibility(age, is_citizen=True, has_license=False, has_work_permit=True):
    return {
        "voting": age >= 18 and is_citizen,
        "driving": age >= 18 and has_license,
        "employment": age >= 16 and has_work_permit,
    }


if __name__ == "__main__":
    print(check_eligibility(age=19, is_citizen=True, has_license=True, has_work_permit=True))
