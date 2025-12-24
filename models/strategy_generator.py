import os
import sys
import json
from openai import OpenAI
from dotenv import load_dotenv

# Fix path to reach 'data' folder
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from data.industry_benchmarks import compare_to_benchmark

# Load HF_TOKEN from .env
load_dotenv()

class StrategyGenerator:
    def __init__(self):
        # We use the OpenAI client pointed at Hugging Face's router
        self.client = OpenAI(
            base_url="https://router.huggingface.co/v1",
            api_key=os.environ.get("HF_TOKEN"),
        )
        # Switching to a highly stable model on the router
        self.model_id = "meta-llama/Llama-3.1-8B-Instruct" 

    def generate_plan(self, company_name, sector, company_metrics, context=""):
        """
        Calculates gaps and generates a 10-point ENVIRONMENTAL strategy.
        Accepts 'context' to fix the Orchestrator TypeError.
        """
        # 1. Identify Gaps
        gaps = []
        for metric, val in company_metrics.items():
            result = compare_to_benchmark(val, sector, metric)
            if result['status'] != "unknown" and result['severity'] != "low":
                gaps.append({
                    "metric": metric,
                    "current_value": val,
                    "industry_avg": result['benchmark_avg'],
                    "deviation": f"{result['deviation_pct']}%"
                })

        # 2. Build the Strategic Prompt (STRICT ENVIRONMENTAL FOCUS)
        system_msg = (
            "You are a professional Environmental Sustainability Consultant. "
            "Your expertise is strictly limited to Environmental metrics (Carbon, Energy, Waste, Water). "
            "Do NOT provide advice on Social issues, Diversity (DEI), Cybersecurity, or Corporate Governance."
        )
        
        user_msg = f"""
        Instructions: {context}

        Analyze these ENVIRONMENTAL performance gaps for {company_name} in the {sector} sector:
        {json.dumps(gaps, indent=2)}

        Provide a 10-point Actionable ENVIRONMENTAL Strategy Report:
        - 3 Quick Wins (Immediate impact)
        - 4 Mid-term Goals (Operational changes)
        - 3 Long-term Transformations (Strategic shifts)
        
        Ensure strategies are technically specific to the {sector} industry and ignore all non-environmental factors.
        """

        # 3. Call the API
        try:
            completion = self.client.chat.completions.create(
                model=self.model_id,
                messages=[
                    {"role": "system", "content": system_msg},
                    {"role": "user", "content": user_msg}
                ],
                max_tokens=1000,
                temperature=0.7 # Added for better strategic variety
            )
            return completion.choices[0].message.content
        except Exception as e:
            return f"API Error: {str(e)}"

# --- TEST ---
if __name__ == "__main__":
    gen = StrategyGenerator()
    test_data = {"renewable_energy_pct": 25, "waste_recycling_rate": 40}
    # Pass a test context to verify it works
    report = gen.generate_plan("EcoTech", "technology", test_data, context="STRICT ENVIRONMENTAL FOCUS")
    print("\n" + report)