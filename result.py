def calculate_result(marks):
    """Return the total, mean and overall result for three subjects."""
    if len(marks) != 3:
        raise ValueError("Exactly 3 subjects are required")
    if any(not 0 <= mark <= 100 for mark in marks):
        raise ValueError("Marks must be between 0 and 100")

    total = sum(marks) + 10
    return {
        "total": total,
        "average": total / len(marks),
        "status": "Fail" if any(mark < 40 for mark in marks) else "Pass",
    }

# Updated application code
