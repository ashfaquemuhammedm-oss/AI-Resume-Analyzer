class DecisionEngine:

    def hiringDecision(self, score):

        if score >= 0.7:
            return "Strong Hire"

        elif score >= 0.5:
            return "Possible Hire"

        else:
            return "Not Selected"