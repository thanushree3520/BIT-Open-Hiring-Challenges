def calculate_average(marks):
    return sum(marks) / len(marks)


def find_highest(marks):
    return max(marks)


def find_lowest(marks):
    return min(marks)


def check_result(marks):
    if marks >= 40:
        return "Pass"
    else:
        return "Fail"
