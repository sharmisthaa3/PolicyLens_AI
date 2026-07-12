class AISuggestionEngine:

    def __init__(self):
        pass

    # -----------------------------------------
    # Generate Suggestions
    # -----------------------------------------

    def generate(
        self,
        conflicts,
        duplicates,
        stale,
        compliance
    ):

        suggestions = []

        # -------------------------------
        # Conflict Suggestions
        # -------------------------------

        for item in conflicts:

            suggestions.append(

                f"Review '{item['policy1']}' and '{item['policy2']}' because they contain contradictory requirements."

            )

        # -------------------------------
        # Duplicate Suggestions
        # -------------------------------

        for item in duplicates:

            suggestions.append(

                f"Merge '{item['policy1']}' and '{item['policy2']}' to eliminate duplicate policy statements."

            )

        # -------------------------------
        # Stale Policy Suggestions
        # -------------------------------

        for item in stale:

            suggestions.append(

                f"Update '{item['policy']}' because {item['reason'].lower()}."

            )

        # -------------------------------
        # Compliance Suggestions
        # -------------------------------

        score = compliance["score"]

        if score >= 90:

            suggestions.append(

                "Overall compliance is excellent. Continue periodic policy reviews."

            )

        elif score >= 75:

            suggestions.append(

                "Compliance is good. Resolve remaining issues to improve governance."

            )

        elif score >= 60:

            suggestions.append(

                "Compliance requires improvement. Prioritize resolving policy conflicts."

            )

        else:

            suggestions.append(

                "Compliance is poor. Conduct a complete policy review immediately."

            )

        # Remove duplicates while preserving order
        unique = []

        for suggestion in suggestions:

            if suggestion not in unique:

                unique.append(suggestion)

        return unique


# ==========================================
# Public Function
# ==========================================

def generate_ai_suggestions(

    conflicts,

    duplicates,

    stale,

    compliance

):

    engine = AISuggestionEngine()

    return engine.generate(

        conflicts,

        duplicates,

        stale,

        compliance

    )