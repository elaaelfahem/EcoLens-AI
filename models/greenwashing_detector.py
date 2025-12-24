from transformers import pipeline

class EcolensGreenwashDetector:
    def __init__(self, model_path="./models/esg_model_v1"):
        """
        Room 1: The Extractor
        Loads YOUR fine-tuned model to find Metrics, Values, and Units.
        """
        print(f"Loading Ecolens Model from {model_path}...")
        self.ner_pipe = pipeline(
            "ner", 
            model=model_path, 
            tokenizer=model_path, 
            aggregation_strategy="simple"
        )

    def analyze_sentence(self, sentence):
        """
        Room 2: The Audit Logic
        Checks if the sentence has the 'Ingredients' of a real claim.
        """
        # Run your fine-tuned model
        entities = self.ner_pipe(sentence)
        
        # Check for specific tags
        found_tags = [ent['entity_group'] for ent in entities]
        has_metric = "METRIC" in found_tags
        has_value = "VALUE" in found_tags
        has_unit = "UNIT" in found_tags

        # Determine the Greenwashing Risk
        if not has_metric and not has_value:
            risk = "HIGH"
            reason = "Pure marketing fluff. No environmental metrics or data found."
        elif has_metric and not has_value:
            risk = "MEDIUM"
            reason = "Vague claim. Mentions a metric (e.g., 'carbon') but provides no numbers."
        elif has_metric and has_value and not has_unit:
            risk = "LOW"
            reason = "Partial data. Has numbers but missing units (e.g., tons, kWh)."
        else:
            risk = "NONE"
            reason = "Transparent claim with metric, value, and unit."

        return {
            "sentence": sentence,
            "risk_level": risk,
            "reason": reason,
            "extracted_facts": entities
        }

# --- TEST SECTION ---
if __name__ == "__main__":
    # Initialize using your model's folder
    detector = EcolensGreenwashDetector()

    test_sentences = [
        "We are a green company that loves the planet.", # Should be HIGH risk
        "Our team is working hard to reduce carbon emissions.", # Should be MEDIUM risk
        "In 2023, we reduced Scope 1 emissions by 45,000 tons." # Should be NONE/LOW risk
    ]

    print("\n=== ECOLENS GREENWASHING AUDIT ===")
    for sent in test_sentences:
        report = detector.analyze_sentence(sent)
        print(f"\nTEXT: {report['sentence']}")
        print(f"RISK: {report['risk_level']}")
        print(f"WHY:  {report['reason']}")