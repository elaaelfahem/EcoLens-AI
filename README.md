# 🌿 EcoLens AI: Intelligent Environmental Auditor
### 🏆 **3rd Place Winner - Green AI hackathon 2025**
[EcoLens win](assets/1766512431827.jfif)


**EcoLens AI** is an automated auditing platform designed to combat "Greenwashing." It deconstructs corporate sustainability claims, cross-references them with hard industry data, and generates a **Prescriptive 10-Point Strategic Roadmap** to bridge environmental performance gaps.


---

## 🚀 The Vision: From Audit to Action
In an era of vague "Net Zero" promises, EcoLens provides a technical "Trust-but-Verify" layer. While most tools simply score a company, EcoLens identifies specific **Performance Gaps** and synthesizes a data-driven strategy to fix them.

[EcoLens DEMO](assets/Capture%20d'écran%202025-12-21%20102035.png)

## 🛠️ Technical Architecture
We engineered a specialized **"Selective-Processing Pipeline"** to handle heavy document analysis on resource-constrained hardware (8GB RAM).

### **1. Hybrid Extraction Engine**
Precision is critical in environmental auditing. We developed a two-tier system:
- **NLP (Transformer-based):** Understands the nuanced context of environmental claims (e.g., distinguishing between "Carbon Neutrality" and "Absolute Emission Reductions").
- **Regex Layer:** Acts as a safety net to ensure **100% numerical precision** for critical metrics like Metric Tons of CO2e and kWh.

### **2. Selective Ingestion & Optimization**
To maintain stability on 8GB RAM machines, the system utilizes **Targeted Page Scanning**. By focusing on the first 8-10 pages (where Executive Summaries and ESG Data Tables reside), we maximize data density while minimizing memory overhead.

### **3. Prescriptive Strategy Engine (Llama 3.1)**
This is the "Brain" of EcoLens. Once gaps are identified via benchmarking, the system feeds this data into **Meta Llama 3.1-8B-Instruct** to generate a custom 10-point roadmap:
- **3 Quick Wins:** Immediate operational improvements (0-6 months).
- **4 Mid-term Goals:** Strategic supply chain or energy transitions (6-24 months).
- **3 Long-term Transformations:** High-impact shifts like circular economy redesigns (2+ years).
- **Strict Constraint Logic:** The model is strictly constrained to **Environmental (E)** metrics, ensuring professional-grade focus without the "noise" of non-ecological data.



---

## 📊 Feature Set
- **Automated Data Ingestion:** High-speed extraction from complex PDF disclosures.
- **Benchmarking Engine:** Real-time comparison of company metrics against sector-specific averages.
- **Greenwash Risk Detection:** Flags discrepancies between qualitative "commitments" and quantitative "performance."
- **Actionable Roadmaps:** Moves beyond scoring to provide a prioritized task list for sustainability teams.



## 💻 Tech Stack
- **Core:** Python 3.10
- **Interface:** Streamlit
- **Intelligence:** Llama 3.1-8B (Hugging Face Inference API)
- **Document Processing:** PyPDF2
- **Hardware Monitoring:** Psutil (Real-time resource tracking)

## 📈 Future Roadmap
- [ ] **Multi-Year Trend Analysis:** Tracking a company's progress (or regression) over a 5-year window.
- [ ] **Financial Impact Estimator:** Calculating the potential cost of carbon taxes based on identified gaps.
- [ ] **Direct ERP Integration:** Pulling real-time data from corporate systems for continuous auditing.

---
*Developed for the 2025 Hackathon. 3rd Place Finish.*