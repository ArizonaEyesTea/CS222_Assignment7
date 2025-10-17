def calculate_grade(score):
    if not isinstance(score, (int, float)):
        raise TypeError("has to be be an integer or float nothing else.")
    
    if score < 0 or score > 100:
        raise ValueError("Scoreing has to be withing 0 to 100 no  more or less.")
    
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