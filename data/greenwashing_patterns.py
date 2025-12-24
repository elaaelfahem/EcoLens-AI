# data/greenwashing_patterns.py
"""
Greenwashing detection patterns and red flags for sustainability reporting.
Based on FTC Green Guides, EU Green Claims Directive, and academic research.
"""

# Vague environmental claims without specific data
VAGUE_TERMS = [
    "eco-friendly",
    "environmentally friendly",
    "green",
    "sustainable",
    "natural",
    "clean",
    "carbon neutral",
    "net zero",
    "climate positive",
    "earth-friendly",
    "planet-friendly",
    "responsible",
    "conscious"
]

# Red flag patterns in text
RED_FLAG_PATTERNS = {
    "vague_language": {
        "severity": "medium",
        "triggers": VAGUE_TERMS,
        "description": "Uses vague environmental terms without specific metrics or evidence"
    },
    
    "cherry_picking": {
        "severity": "high",
        "indicators": [
            "only reports scope 1 and 2",
            "excludes scope 3",
            "selective disclosure",
            "partial reporting",
            "limited to select facilities"
        ],
        "description": "Reports only favorable metrics while omitting significant emissions"
    },
    
    "unverified_claims": {
        "severity": "high",
        "indicators": [
            "carbon neutral without offsets",
            "net zero without pathway",
            "100% renewable without RECs",
            "climate positive without verification"
        ],
        "description": "Makes bold claims without third-party verification or evidence"
    },
    
    "misleading_baselines": {
        "severity": "medium",
        "indicators": [
            "vs 2019",  # Cherry-picked high emission year
            "normalized per revenue",  # Can hide absolute increases
            "intensity metrics only"
        ],
        "description": "Uses convenient baselines to show improvements"
    },
    
    "hidden_tradeoffs": {
        "severity": "medium",
        "indicators": [
            "focuses only on carbon",
            "ignores water",
            "no waste data",
            "missing biodiversity impact"
        ],
        "description": "Highlights one metric while ignoring negative impacts elsewhere"
    }
}


# Suspicious metric patterns
SUSPICIOUS_METRICS = {
    "impossible_reduction": {
        "description": "Year-over-year reductions that seem unrealistic without major changes",
        "thresholds": {
            "co2_reduction_1yr": 50,      # >50% reduction in 1 year
            "co2_reduction_3yr": 80,      # >80% reduction in 3 years
            "energy_reduction_1yr": 40,    # >40% reduction in 1 year
        }
    },
    
    "too_good_to_be_true": {
        "description": "Performance significantly better than industry leaders",
        "checks": [
            "renewable_energy > 95% without proof",
            "waste_recycling > 95% without certification",
            "zero_emissions without technology explanation"
        ]
    },
    
    "missing_context": {
        "description": "Provides percentages without absolute numbers",
        "red_flags": [
            "50% reduction (but no baseline)",
            "increased efficiency (but total emissions up)",
            "per-unit improvements (but volume doubled)"
        ]
    },
    
    "suspiciously_round_numbers": {
        "description": "All metrics are round numbers suggesting estimation not measurement",
        "pattern": "multiple metrics ending in 0 or 5"
    }
}


# Critical missing elements
REQUIRED_DISCLOSURES = {
    "scope_3_emissions": {
        "importance": "critical",
        "reason": "Often 75-95% of total emissions for most companies",
        "missing_if": "no scope 3 data AND claims to be sustainable"
    },
    
    "third_party_verification": {
        "importance": "high",
        "reason": "Independent validation of claims",
        "missing_if": "no mention of audit, certification, or verification"
    },
    
    "absolute_emissions": {
        "importance": "high",
        "reason": "Intensity metrics can hide total increases",
        "missing_if": "only intensity metrics, no absolute totals"
    },
    
    "forward_targets": {
        "importance": "medium",
        "reason": "Science-based targets show commitment",
        "missing_if": "no 2030/2050 targets or SBTi commitment"
    },
    
    "methodology": {
        "importance": "medium",
        "reason": "Transparency in calculation methods",
        "missing_if": "no explanation of calculation methodology"
    }
}


# Greenwashing score calculation weights
SCORE_WEIGHTS = {
    "vague_claims_without_data": 15,
    "missing_scope3": 25,
    "unverified_bold_claims": 20,
    "suspiciously_low_metrics": 15,
    "cherry_picked_data": 10,
    "no_third_party_verification": 10,
    "missing_methodology": 5
}


def calculate_greenwashing_score(flags):
    """
    Calculate overall greenwashing risk score (0-100).
    
    Args:
        flags (list): List of detected red flags
        
    Returns:
        int: Score from 0 (clean) to 100 (high greenwashing risk)
    """
    score = 0
    
    for flag in flags:
        flag_type = flag.get("type", "")
        weight = SCORE_WEIGHTS.get(flag_type, 5)
        
        # Adjust by severity
        severity_multiplier = {
            "low": 0.5,
            "medium": 1.0,
            "high": 1.5,
            "critical": 2.0
        }
        
        multiplier = severity_multiplier.get(flag.get("severity", "medium"), 1.0)
        score += weight * multiplier
    
    # Cap at 100
    return min(int(score), 100)


def get_greenwashing_level(score):
    """
    Convert score to risk level.
    
    Args:
        score (int): Greenwashing score (0-100)
        
    Returns:
        dict: Risk level and description
    """
    if score < 20:
        return {
            "level": "low",
            "label": "Low Risk",
            "color": "green",
            "message": "Report appears transparent with minimal red flags"
        }
    elif score < 40:
        return {
            "level": "moderate",
            "label": "Moderate Risk",
            "color": "yellow",
            "message": "Some concerns present, recommend further verification"
        }
    elif score < 60:
        return {
            "level": "high",
            "label": "High Risk",
            "color": "orange",
            "message": "Multiple red flags detected, significant greenwashing risk"
        }
    else:
        return {
            "level": "critical",
            "label": "Critical Risk",
            "color": "red",
            "message": "Severe greenwashing indicators, report lacks credibility"
        }


# Common greenwashing tactics by industry
INDUSTRY_SPECIFIC_TACTICS = {
    "fashion": [
        "sustainable collection (5% of total)",
        "recycled materials (without percentage)",
        "eco-friendly line (greenwashing subset)"
    ],
    
    "oil_gas": [
        "carbon neutral gas (offsets without reduction)",
        "clean natural gas (still fossil fuel)",
        "investing in renewables (1% of capex)"
    ],
    
    "airlines": [
        "sustainable aviation fuel (without volume)",
        "carbon offset programs (without reduction)",
        "fuel efficiency (but flying more)"
    ],
    
    "food": [
        "natural ingredients (meaningless term)",
        "locally sourced (small percentage)",
        "organic (one ingredient)"
    ],
    
    "technology": [
        "carbon neutral cloud (purchased offsets only)",
        "100% renewable (RECs, not actual usage)",
        "net zero operations (excluding scope 3)"
    ]
}


def check_industry_specific_tactics(sector, report_text):
    """
    Check for industry-specific greenwashing tactics.
    
    Args:
        sector (str): Company sector
        report_text (str): Report content
        
    Returns:
        list: Found tactics
    """
    tactics = INDUSTRY_SPECIFIC_TACTICS.get(sector.lower(), [])
    found_tactics = []
    
    report_lower = report_text.lower()
    
    for tactic in tactics:
        if any(phrase in report_lower for phrase in tactic.lower().split()):
            found_tactics.append({
                "tactic": tactic,
                "severity": "medium"
            })
    
    return found_tactics