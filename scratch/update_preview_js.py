with open('preview.html', 'r', encoding='utf-8') as f:
    html = f.read()

start_marker = '    const PROJECTS = ['
end_marker = '    let currentIndex = 0;'

start_pos = html.find(start_marker)
end_pos = html.find(end_marker)

print('start_pos:', start_pos)
print('end_pos:', end_pos)

new_projects_js = """    const PROJECTS = [
      {
        title: "Yara – Transit Intelligence",
        domain: "REAL-TIME TELEMETRY & TRANSIT VISIBILITY",
        img: "assets/project-yara.png",
        repo: "https://github.com/kaaviyavarshini/Yara",
        pts: "PTS 05880 • FS/SERPENTINE",
        aspect: "1400×900 / LIVE TRANSIT HUD",
        stat: "< 2.0S SPRINT · 1 HZ KALMAN",
        desc: "Real-time transit monitoring with live telemetry, ETA prediction, and occupancy tracking; processes bus telemetry at 1 Hz with Kalman-filtered positioning and documented < 2 s event-to-dashboard latency.",
        meta: [
          { key: "Pipeline Frequency", val: "1.00 Hz Ingest Stream" },
          { key: "Latency SLA", val: "< 2 s Event-to-Dashboard" },
          { key: "State Filter", val: "4-State Kalman Velocity Tracking" },
          { key: "Protocol Stack", val: "MQTT Broker (QoS 1) + SSE Stream" },
          { key: "Mapping Frontend", val: "React 18 · Leaflet · SVG Corridor Radar" }
        ],
        tags: ["Python", "FastAPI", "NumPy", "MQTT", "React", "Leaflet", "SSE", "Docker"]
      },
      {
        title: "Nexus Solo",
        domain: "MULTI-AGENT CREATOR MANAGEMENT",
        img: "assets/project-nexus-solo.png",
        repo: "https://github.com/kaaviyavarshini/Nexus-Solo",
        pts: "PTS 05620 • FS/VORTEX",
        aspect: "1400×900 / AGENT GRAPH HUD",
        stat: "5 LANGGRAPH AGENTS · 10 LANGUAGES",
        desc: "Multi-agent creator-management system for content, trend monitoring, crisis detection, deals, and analytics; coordinates 5 specialized agents across creator workflows with support for 10 Indian languages.",
        meta: [
          { key: "Agent Graph", val: "5 Specialized LangGraph Supervisors" },
          { key: "Creator DNA", val: "Calibrated Tone, Humor, & Cadence Model" },
          { key: "Languages", val: "10 Indian Languages (ta, hi, te, ml, kn...)" },
          { key: "Vector Storage", val: "PostgreSQL pgvector + Redis Cache" },
          { key: "Capabilities", val: "Trend Radar, Crisis Guard, Deal Parser" }
        ],
        tags: ["Python", "LangGraph", "PostgreSQL", "Redis", "FastAPI", "Multi-Agent"]
      },
      {
        title: "MicroGrid Simulator",
        domain: "CRITICAL HOSPITAL ENERGY ORCHESTRATION",
        img: "assets/project-microgrid-real.png",
        repo: "https://github.com/kaaviyavarshini/microgrid_simulation",
        pts: "PTS 05410 • FS/LATTICE",
        aspect: "1960×1120 / REAL TELEMETRY",
        stat: "ZERO-BLACKOUT · PuLP LP",
        desc: "Hospital microgrid simulation for resilient power allocation during grid failures; simulates a 130 kW solar system, 300 kWh battery, and 100 kW diesel generator with state-of-charge monitoring.",
        meta: [
          { key: "Optimization Engine", val: "PuLP Linear Programming (LP)" },
          { key: "Power Sources", val: "130 kW Solar · 300 kWh BESS · 100 kW Diesel" },
          { key: "Reliability Guarantee", val: "Deterministic Zero-Blackout Hospital Load" },
          { key: "Control Invariants", val: "Automated Load Shedding & SOC Bounds" },
          { key: "Telemetry Engine", val: "24-Hour Real-Time Power Dispatch Curve" }
        ],
        tags: ["Python", "PuLP LP", "NumPy", "Pandas", "Matplotlib", "Optimization"]
      },
      {
        title: "Sentinel",
        domain: "AUTONOMOUS MULTI-CLOUD COST OPTIMIZATION",
        img: "assets/project-sentinel.png",
        repo: "https://github.com/kaaviyavarshini/Sentinel",
        pts: "PTS 05190 • FS/GALAXY",
        aspect: "1400×900 / MULTI-CLOUD AUDIT HUD",
        stat: "0–100 CONFIDENCE · AWS/GCP/AZURE",
        desc: "Cloud cost optimization system analyzing 30-day utilization and billing data to generate resource recommendations with 0–100 confidence scores across AWS, GCP, and Azure with immutable audit logs.",
        meta: [
          { key: "Multi-Cloud Coverage", val: "AWS, GCP, & Azure Utilization Ingest" },
          { key: "Confidence Scoring", val: "0–100 Statistical Workload Confidence" },
          { key: "Automated Execution", val: "Terraform Plan Gen & Rollback Snapshots" },
          { key: "Rate-Limiting Guard", val: "Max 10 Changes / Hour Limit Enforced" },
          { key: "Audit Ledger", val: "Immutable PostgreSQL Hash-Chained Logs" }
        ],
        tags: ["Next.js", "FastAPI", "Python", "PostgreSQL", "Redis", "Terraform", "Cloud"]
      },
      {
        title: "GigShield",
        domain: "PARAMETRIC INCOME DISRUPTION INSURANCE",
        img: "assets/project-gigshield.png",
        repo: "https://github.com/kaaviyavarshini/GigShield",
        pts: "PTS 04890 • FS/TORUS",
        aspect: "1400×900 / LIVE PARAMETRIC INTERFACE",
        stat: "0.30/0.60 FRAUD SCORE · ZERO-TOUCH UPI",
        desc: "Parametric income-protection system for delivery workers affected by weather and local disruptions; monitors weather, air-quality, government-alert, and platform-health signals at 5-minute intervals.",
        meta: [
          { key: "Target Persona", val: "Food Delivery Partners (Swiggy / Zomato)" },
          { key: "Telemetry Signals", val: "Weather, AQI, & Heat at 5-Min Intervals" },
          { key: "Fraud Model", val: "0.30 / 0.60 XGBoost Anomaly Thresholds" },
          { key: "Settlement Mechanism", val: "Instant Zero-Touch UPI Disbursement" },
          { key: "Client Architecture", val: "React 18 · TypeScript · Tailwind · Node.js" }
        ],
        tags: ["React", "TypeScript", "Node.js", "Python", "FastAPI", "XGBoost", "PostgreSQL", "UPI"]
      },
      {
        title: "Microplastics Detection in Water System",
        domain: "COMPUTER VISION WATER QUALITY FORENSICS",
        img: "assets/project-microplastics-real.png",
        repo: "https://github.com/kaaviyavarshini/Microplastics-Detection-in-Water-System",
        pts: "PTS 04820 • FS/SERPENTINE",
        aspect: "1376×768 / NEXT.JS CV INTERFACE",
        stat: "97.4% CNN CONFIDENCE · WQI ALERTS",
        desc: "Computer-vision pipeline for identifying microplastic particles and monitoring water quality; detects and classifies Plastic, Fiber, and Polymer particles from microscope imagery with 97.4% CNN confidence.",
        meta: [
          { key: "Classification Target", val: "Plastic, Fiber, & Polymer Micro-Particles" },
          { key: "Model Performance", val: "97.4% Test Accuracy Custom Deep CNN" },
          { key: "Video Processing", val: "OpenCV Stream Profiling & Particle Segmentation" },
          { key: "Environmental Metrics", val: "Automated Water Quality Index (WQI) Alerts" },
          { key: "User Interface", val: "Next.js Interactive Detection Dashboard" }
        ],
        tags: ["TypeScript", "Computer Vision", "CNN", "TensorFlow", "OpenCV", "Next.js", "Python"]
      }
    ];

"""

if start_pos != -1 and end_pos != -1:
    updated_html = html[:start_pos] + new_projects_js + html[end_pos:]
    with open('preview.html', 'w', encoding='utf-8') as f:
        f.write(updated_html)
    print("SUCCESS: Updated preview.html with resume projects!")
else:
    print("FAILED to find markers in preview.html")
