class ComplianceChecker:

    def __init__(self):

        self.max_score = 100

    # -----------------------------------------
    # Calculate Compliance Score
    # -----------------------------------------

    def calculate(
        self,
        total_policies,
        conflicts,
        duplicates,
        stale
    ):

        score = self.max_score

        # Deduct points for conflicts
        score -= len(conflicts) * 5

        # Deduct points for duplicates
        score -= len(duplicates) * 2

        # Deduct points for stale policies
        score -= len(stale) * 3

        # Prevent negative score
        if score < 0:
            score = 0

        # Compliance level
        if score >= 90:
            level = "Excellent"

        elif score >= 75:
            level = "Good"

        elif score >= 60:
            level = "Needs Improvement"

        else:
            level = "Poor"

        return {

            "total_policies": total_policies,

            "conflicts": len(conflicts),

            "duplicates": len(duplicates),

            "stale": len(stale),

            "score": score,

            "level": level

        }


# ==========================================
# Public Function
# ==========================================

def calculate_compliance(
    total_policies,
    conflicts,
    duplicates,
    stale
):

    checker = ComplianceChecker()

    return checker.calculate(
        total_policies,
        conflicts,
        duplicates,
        stale
    )