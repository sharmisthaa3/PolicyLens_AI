from collections import defaultdict


class ImpactAnalyzer:

    def __init__(self):
        pass

    # -----------------------------------------
    # Analyze Policy Impact
    # -----------------------------------------

    def analyze(self, parsed_policies):

        subject_map = defaultdict(list)

        # Group policies by subject
        for item in parsed_policies:

            subject = item["subject"].strip().lower()

            if subject != "":

                subject_map[subject].append(item["policy"])

        impacts = []

        visited = set()

        # Find connected policies
        for subject, policy_list in subject_map.items():

            unique_policies = list(set(policy_list))

            if len(unique_policies) < 2:
                continue

            for policy in unique_policies:

                related = [

                    p for p in unique_policies

                    if p != policy

                ]

                key = (policy, tuple(sorted(related)))

                if key in visited:
                    continue

                visited.add(key)

                impacts.append({

                    "policy": policy,

                    "subject": subject,

                    "affected_policies": related,

                    "message": f"Updating '{policy}' may affect {', '.join(related)} because they share the subject '{subject}'."

                })

        return impacts


# ==========================================
# Public Function
# ==========================================

def analyze_impact(parsed_policies):

    analyzer = ImpactAnalyzer()

    return analyzer.analyze(parsed_policies)