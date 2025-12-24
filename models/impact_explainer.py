class ImpactExplainer:
    def __init__(self):
        # Conversion Constants (Approximate EPA/Industry Standards)
        self.conversions = {
            "CO2": {
                "unit": "tons",
                "comparisons": [
                    {"label": "passenger vehicles driven for one year", "factor": 0.22}, # 1 car ≈ 4.6 tons/year
                    {"label": "tree seedlings grown for 10 years", "factor": 16.5}
                ]
            },
            "ENERGY": {
                "unit": "MWh",
                "comparisons": [
                    {"label": "homes powered for one year", "factor": 0.09}, # 1 home ≈ 11 MWh/year
                    {"label": "smartphones charged", "factor": 88000}
                ]
            },
            "WATER": {
                "unit": "cubic meters",
                "comparisons": [
                    {"label": "Olympic-sized swimming pools", "factor": 0.0004}, # 1 pool ≈ 2500 m3
                    {"label": "average daily showers", "factor": 15.0}
                ]
            }
        }

    def explain(self, metric_type, value):
        """Generates real-world comparisons for a given value."""
        if metric_type.upper() not in self.conversions:
            return f"Impact of {value} units of {metric_type} analyzed."

        data = self.conversions[metric_type.upper()]
        narrative = f"This {value} {data['unit']} of {metric_type} is equivalent to:\n"
        
        comparisons = []
        for item in data['comparisons']:
            converted_val = round(value * item['factor'], 2)
            comparisons.append(f"• {converted_val:,} {item['label']}")
        
        return narrative + "\n".join(comparisons)
    def predict_trajectory(self, current_val, past_val, current_year):
        """
        Calculates the trend and predicts the Net Zero year.
        """
        if current_val >= past_val:
            return "📈 Trend: Increasing. The company is currently moving away from Net Zero."
        
        reduction = past_val - current_val
        reduction_rate = (reduction / past_val) * 100
        
        # Simple Linear Projection: How many years until 0?
        years_to_zero = current_val / reduction
        net_zero_year = int(current_year + years_to_zero)
        
        return {
            "annual_reduction_rate": f"{reduction_rate:.2f}%",
            "projected_net_zero": net_zero_year,
            "status": f"On track to hit Net Zero by {net_zero_year} if this pace continues."
        }

# --- TEST TRAJECTORY ---
if __name__ == "__main__":
    explainer = ImpactExplainer()
    # Let's say: 2022 was 50,000 tons, 2023 is 45,000 tons
    trajectory = explainer.predict_trajectory(45000, 50000, 2023)
    print("\n=== FUTURE TRAJECTORY ===")
    print(f"Reduction Rate: {trajectory['annual_reduction_rate']}")
    print(f"Net Zero Year:  {trajectory['projected_net_zero']}")
    print(f"Status:         {trajectory['status']}")

# --- TEST SECTION ---
if __name__ == "__main__":
    explainer = ImpactExplainer()
    
    # Example: 45,000 tons of CO2 from your previous audit
    print(explainer.explain("CO2", 45000))
    print("\n" + explainer.explain("ENERGY", 500))