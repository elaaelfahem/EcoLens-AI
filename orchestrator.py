import sys
import os
import re

# Add project root to path for local imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models.greenwashing_detector import EcolensGreenwashDetector
from models.impact_explainer import ImpactExplainer
from models.strategy_generator import StrategyGenerator

class EcolensOrchestrator:
    def __init__(self):
        print("Initializing Ecolens Engine...")
        self.detector = EcolensGreenwashDetector()
        self.explainer = ImpactExplainer()
        self.strategist = StrategyGenerator()

    def _extract_metrics_hybrid(self, raw_facts, original_text):
        """
        Combines NER model output with Regex to ensure no data is lost.
        Focuses only on Environmental metrics (CO2, Waste, Energy).
        """
        extracted = {}
        
        # 1. Process NER Model output
        if isinstance(raw_facts, list):
            for item in raw_facts:
                entity = item.get('entity', '').upper()
                word = str(item.get('word', '')).strip()
                # STRICT ENVIRONMENTAL FILTER
                if any(m in entity for m in ['CO2', 'WASTE', 'EMISSION', 'RECYCLING', 'ENERGY']):
                    val_match = re.search(r'(\d+[\.,]?\d*)', word)
                    if val_match:
                        extracted[entity] = float(val_match.group(1).replace(',', ''))

        # 2. Regex Fallback
        patterns = {
            'CO2_FALLBACK': r'(\d+,?\d*)\s*(?:tons? of CO2|carbon footprint)',
            'WASTE_FALLBACK': r'(\d+,?\d*)\s*(?:tons? of waste|recycled|waste diverted)',
            'RENEWABLE_FALLBACK': r'(\d+,?\d*)\s*(?:% renewable|renewable energy)'
        }

        for key, pattern in patterns.items():
            match = re.search(pattern, original_text, re.IGNORECASE)
            if match and not any(key.split('_')[0] in k for k in extracted):
                val = float(match.group(1).replace(',', ''))
                extracted[key] = val
        
        return extracted

    def run_full_audit(self, company_name, sector, text):
        print(f"\n{'='*60}")
        print(f"🚀 ECOLENS ENVIRONMENTAL AUDIT: {company_name.upper()} ({sector.upper()})")
        print(f"{'='*60}")

        # --- STEP 1: DETECTOR ---
        print("\n[1/3] Analyzing text for greenwashing risk...")
        audit_result = self.detector.analyze_sentence(text)
        risk = audit_result.get('risk_level', 'Unknown')
        raw_facts = audit_result.get('extracted_facts', [])
        
        # --- STEP 2: IMPACT EXPLAINER ---
        print("\n[2/3] Translating environmental metrics...")
        facts = self._extract_metrics_hybrid(raw_facts, text)
        impact_summaries = []
        
        if facts:
            for metric_key, value in facts.items():
                category = metric_key.split('_')[0] 
                explanation = self.explainer.explain(category, value)
                impact_summaries.append(explanation)
                print(f"▶ {explanation}")
        else:
            print("⚠️ No specific environmental metrics detected.")

        # --- STEP 3: STRATEGY GENERATOR ---
        print("\n[3/3] Generating Environmental-only Strategy...")
        
        # IMPORTANT: We add a strict 'env_only' flag or context to our strategist call
        # Make sure to update your StrategyGenerator.generate_plan to handle this if needed
        strategy = self.strategist.generate_plan(
            company_name, 
            sector, 
            facts,
            context="STRICT ENVIRONMENTAL FOCUS. IGNORE SOCIAL/GOVERNANCE/DIVERSITY."
        )
        
        print("\n" + "="*25 + " FINAL REPORT " + "="*25)
        print(strategy)
        
        return {
            "risk": risk,
            "facts": facts,
            "impact": impact_summaries,
            "strategy": strategy
        }

if __name__ == "__main__":
    orch = EcolensOrchestrator()
    sample = "Amazon reduced 1.5 million tons of CO2 but absolute emissions grew 2%."
    orch.run_full_audit("Amazon", "retail", sample)