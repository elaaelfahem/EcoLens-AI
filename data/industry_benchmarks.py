# data/industry_benchmarks.py
"""
Industry benchmark data for sustainability metrics across different sectors.
Values based on 2023-2024 industry averages from CDP, GRI, and SASB reports.
"""

BENCHMARKS = {
    "technology": {
        "description": "Software, hardware, IT services, telecommunications",
        "metrics": {
            "co2_scope1_per_employee": {
                "avg": 2.5,      # tons CO2e per employee per year
                "best": 1.2,     # Top 25th percentile
                "worst": 4.8     # Bottom 25th percentile
            },
            "co2_scope2_per_employee": {
                "avg": 1.8,
                "best": 0.5,
                "worst": 3.5
            },
            "co2_scope3_per_revenue": {
                "avg": 45,       # tons CO2e per $1M revenue
                "best": 20,
                "worst": 80
            },
            "energy_intensity": {
                "avg": 0.15,     # MWh per $1M revenue
                "best": 0.08,
                "worst": 0.25
            },
            "renewable_energy_pct": {
                "avg": 65,       # Percentage
                "best": 95,
                "worst": 30
            },
            "water_per_employee": {
                "avg": 25,       # m³ per employee per year
                "best": 10,
                "worst": 50
            },
            "waste_recycling_rate": {
                "avg": 75,       # Percentage
                "best": 90,
                "worst": 50
            }
        }
    },
    
    "manufacturing": {
        "description": "Industrial manufacturing, automotive, aerospace, machinery",
        "metrics": {
            "co2_scope1_per_employee": {
                "avg": 8.5,
                "best": 4.2,
                "worst": 15.0
            },
            "co2_scope2_per_employee": {
                "avg": 4.2,
                "best": 2.0,
                "worst": 8.0
            },
            "co2_scope3_per_revenue": {
                "avg": 120,
                "best": 60,
                "worst": 200
            },
            "energy_intensity": {
                "avg": 0.45,
                "best": 0.25,
                "worst": 0.70
            },
            "renewable_energy_pct": {
                "avg": 35,
                "best": 70,
                "worst": 15
            },
            "water_per_employee": {
                "avg": 180,
                "best": 80,
                "worst": 350
            },
            "waste_recycling_rate": {
                "avg": 65,
                "best": 85,
                "worst": 40
            }
        }
    },
    
    "retail": {
        "description": "Retail stores, e-commerce, consumer goods",
        "metrics": {
            "co2_scope1_per_employee": {
                "avg": 3.2,
                "best": 1.5,
                "worst": 6.0
            },
            "co2_scope2_per_employee": {
                "avg": 2.8,
                "best": 1.2,
                "worst": 5.0
            },
            "co2_scope3_per_revenue": {
                "avg": 85,
                "best": 40,
                "worst": 150
            },
            "energy_intensity": {
                "avg": 0.20,
                "best": 0.12,
                "worst": 0.35
            },
            "renewable_energy_pct": {
                "avg": 45,
                "best": 80,
                "worst": 20
            },
            "water_per_employee": {
                "avg": 35,
                "best": 15,
                "worst": 70
            },
            "waste_recycling_rate": {
                "avg": 60,
                "best": 80,
                "worst": 35
            }
        }
    },
    
    "finance": {
        "description": "Banks, insurance, investment firms, fintech",
        "metrics": {
            "co2_scope1_per_employee": {
                "avg": 1.8,
                "best": 0.8,
                "worst": 3.5
            },
            "co2_scope2_per_employee": {
                "avg": 1.2,
                "best": 0.4,
                "worst": 2.5
            },
            "co2_scope3_per_revenue": {
                "avg": 35,
                "best": 15,
                "worst": 65
            },
            "energy_intensity": {
                "avg": 0.08,
                "best": 0.04,
                "worst": 0.15
            },
            "renewable_energy_pct": {
                "avg": 70,
                "best": 95,
                "worst": 40
            },
            "water_per_employee": {
                "avg": 18,
                "best": 8,
                "worst": 35
            },
            "waste_recycling_rate": {
                "avg": 80,
                "best": 95,
                "worst": 60
            }
        }
    },
    
    "energy": {
        "description": "Oil & gas, utilities, renewable energy",
        "metrics": {
            "co2_scope1_per_employee": {
                "avg": 450,      # Much higher due to direct emissions
                "best": 180,
                "worst": 800
            },
            "co2_scope2_per_employee": {
                "avg": 12,
                "best": 5,
                "worst": 25
            },
            "co2_scope3_per_revenue": {
                "avg": 2500,     # Includes downstream combustion
                "best": 800,
                "worst": 5000
            },
            "energy_intensity": {
                "avg": 2.5,
                "best": 1.2,
                "worst": 4.5
            },
            "renewable_energy_pct": {
                "avg": 25,
                "best": 65,
                "worst": 5
            },
            "water_per_employee": {
                "avg": 850,
                "best": 400,
                "worst": 1500
            },
            "waste_recycling_rate": {
                "avg": 45,
                "best": 70,
                "worst": 25
            }
        }
    },
    
    "food_beverage": {
        "description": "Food production, beverages, agriculture",
        "metrics": {
            "co2_scope1_per_employee": {
                "avg": 6.5,
                "best": 3.0,
                "worst": 12.0
            },
            "co2_scope2_per_employee": {
                "avg": 3.5,
                "best": 1.5,
                "worst": 7.0
            },
            "co2_scope3_per_revenue": {
                "avg": 150,
                "best": 70,
                "worst": 280
            },
            "energy_intensity": {
                "avg": 0.35,
                "best": 0.18,
                "worst": 0.60
            },
            "renewable_energy_pct": {
                "avg": 40,
                "best": 75,
                "worst": 18
            },
            "water_per_employee": {
                "avg": 450,
                "best": 200,
                "worst": 850
            },
            "waste_recycling_rate": {
                "avg": 55,
                "best": 75,
                "worst": 30
            }
        }
    }
}


# Tolerance thresholds for comparison
TOLERANCE = {
    "within_range": 0.15,    # ±15% considered normal
    "concerning": 0.40,       # >40% above average is concerning
    "critical": 0.75          # >75% above average is critical
}


def get_benchmark(sector, metric):
    """
    Retrieve benchmark data for a specific sector and metric.
    
    Args:
        sector (str): Industry sector
        metric (str): Metric name
        
    Returns:
        dict: Benchmark values (avg, best, worst) or None if not found
    """
    sector_lower = sector.lower()
    
    if sector_lower not in BENCHMARKS:
        return None
    
    return BENCHMARKS[sector_lower]["metrics"].get(metric)


def compare_to_benchmark(value, sector, metric):
    """
    Compare a company's metric to industry benchmark.
    
    Args:
        value (float): Company's metric value
        sector (str): Industry sector
        metric (str): Metric name
        
    Returns:
        dict: Comparison result with status and deviation
    """
    benchmark = get_benchmark(sector, metric)
    
    if not benchmark or value is None:
        return {
            "status": "unknown",
            "message": "Insufficient data for comparison"
        }
    
    avg = benchmark["avg"]
    best = benchmark["best"]
    worst = benchmark["worst"]
    
    # Calculate deviation from average
    deviation = (value - avg) / avg if avg != 0 else 0
    
    # Determine status
    if abs(deviation) <= TOLERANCE["within_range"]:
        status = "normal"
        severity = "low"
    elif value <= best * 1.1:  # Within 10% of best performers
        status = "excellent"
        severity = "low"
    elif deviation > TOLERANCE["critical"]:
        status = "critical"
        severity = "high"
    elif deviation > TOLERANCE["concerning"]:
        status = "concerning"
        severity = "medium"
    elif deviation < -TOLERANCE["concerning"]:
        # Suspiciously low - potential greenwashing
        status = "suspiciously_low"
        severity = "medium"
    else:
        status = "above_average" if deviation > 0 else "below_average"
        severity = "low"
    
    return {
        "status": status,
        "severity": severity,
        "value": value,
        "benchmark_avg": avg,
        "benchmark_best": best,
        "benchmark_worst": worst,
        "deviation_pct": round(deviation * 100, 1),
        "percentile": calculate_percentile(value, best, avg, worst)
    }


def calculate_percentile(value, best, avg, worst):
    """
    Estimate percentile ranking (0-100, where 100 is best performance).
    """
    if value <= best:
        return 95
    elif value >= worst:
        return 5
    elif value <= avg:
        # Between best and average (50th-95th percentile)
        ratio = (avg - value) / (avg - best)
        return 50 + (ratio * 45)
    else:
        # Between average and worst (5th-50th percentile)
        ratio = (worst - value) / (worst - avg)
        return 5 + (ratio * 45)


def list_available_sectors():
    """Return list of all available sectors."""
    return list(BENCHMARKS.keys())