import sqlite3
import json
import os
from typing import List, Dict, Any, Optional

DB_PATH = os.path.join(os.path.dirname(__file__), "spatial_studio.db")

def get_db_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db() -> None:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS knowledge_chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tenant_id TEXT NOT NULL,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            embedding TEXT,
            metadata TEXT
        )
    """)
    conn.commit()
    
    # Check if interview_core and agentpress chunks exist; if not, re-seed
    cursor.execute("SELECT COUNT(*) as count FROM knowledge_chunks WHERE tenant_id IN ('interview_core', 'agentpress', 'timple_ai')")
    row = cursor.fetchone()
    if not row or row["count"] < 3:
        cursor.execute("DELETE FROM knowledge_chunks")
        seed_chunks = [
            # 1. Candidate Copilots: Final Round AI
            (
                "interview_core",
                "Final Round AI: Seed Funding, Revenue & Pricing Models",
                "Final Round AI has raised $6.88M in Seed funding led by Uncork Capital, generating ~$4.5M in estimated annual revenue with subscription tiers ranging from $25 to $99+/month, offering real-time AI teleprompter overlays and resume-aligned interview copilot features.",
                json.dumps([0.15, 0.89, 0.34, 0.77]),
                json.dumps({"category": "candidate_copilots", "competitor": "Final Round AI", "funding": "$6.88M"})
            ),
            # 2. Candidate Copilots: LockedIn AI
            (
                "interview_core",
                "LockedIn AI: Ultra-Low Latency Desktop & Audio Copilot",
                "LockedIn AI delivers ~116ms ultra-low latency screenshot and audio streaming during live technical screens, generating ~$770K in estimated annual revenue at a mainstream subscription price point of ~$29/month.",
                json.dumps([0.18, 0.86, 0.37, 0.74]),
                json.dumps({"category": "candidate_copilots", "competitor": "LockedIn AI", "latency_ms": 116})
            ),
            # 3. Candidate Copilots: ParakeetAI
            (
                "interview_core",
                "ParakeetAI: User Scale & Pay-As-You-Go Credit Model",
                "ParakeetAI serves over 1.5M+ active users globally utilizing a flexible pay-as-you-go credit model, allowing candidates to purchase interview assistance tokens on demand without mandatory monthly subscription locks.",
                json.dumps([0.21, 0.84, 0.40, 0.71]),
                json.dumps({"category": "candidate_copilots", "competitor": "ParakeetAI", "users": "1.5M+"})
            ),
            # 4. Candidate Copilots: InterviewFox & Interview Sidekick
            (
                "interview_core",
                "InterviewFox & Interview Sidekick: Multilingual & Company Question Banks",
                "InterviewFox provides a dual-device mobile companion supporting 35+ languages for global candidates, while Interview Sidekick maintains a curated bank of over 16,000+ company-specific interview questions.",
                json.dumps([0.24, 0.82, 0.42, 0.69]),
                json.dumps({"category": "candidate_copilots", "features": "InterviewFox & Interview Sidekick", "languages": "35+"})
            ),
            # 5. Candidate Copilots: Huru.ai & India Entrants
            (
                "interview_core",
                "Huru.ai & India Entrants: Mock Practice & Localized Pricing",
                "Huru.ai specializes in simulated mock interview practice with instant feedback, alongside rapid India-market entrants such as InterviewPilot and Chiku AI offering localized sessions starting at ₹599.",
                json.dumps([0.27, 0.79, 0.45, 0.66]),
                json.dumps({"category": "candidate_copilots", "market": "India Entrants", "pricing_inr": "₹599/session"})
            ),
            # 6. B2B Enterprise AI Recruiters: HireVue
            (
                "interview_core",
                "HireVue: Enterprise Scale, Funding & Estimated Revenue",
                "HireVue is a dominant B2B enterprise AI recruiter platform that has raised $93.4M in total funding, generating an estimated $71.5M–$89M in annual recurring revenue through automated async video interviewing and competency evaluation.",
                json.dumps([0.30, 0.76, 0.48, 0.63]),
                json.dumps({"category": "b2b_recruiters", "competitor": "HireVue", "raised": "$93.4M"})
            ),
            # 7. B2B Enterprise AI Recruiters: Talview
            (
                "interview_core",
                "Talview: Alvy Proctoring & Enterprise Assessment Suite",
                "Talview has raised $21.8M in venture funding, generating $32.8M–$42M in estimated revenue. It features the 'Alvy' AI proctoring engine, multimodal behavioral analysis, and automated remote skill assessments.",
                json.dumps([0.33, 0.73, 0.51, 0.60]),
                json.dumps({"category": "b2b_recruiters", "competitor": "Talview", "raised": "$21.8M"})
            ),
            # 8. B2B Enterprise AI Recruiters: CodeSignal
            (
                "interview_core",
                "CodeSignal: Technical Assessment & Keystroke Anti-Cheating",
                "CodeSignal has raised over $87.5M+ in venture capital, providing enterprise technical screening frameworks (PreScreen, Pluse) equipped with advanced keystroke dynamics and paste-tracking anti-cheating telemetry.",
                json.dumps([0.36, 0.70, 0.54, 0.57]),
                json.dumps({"category": "b2b_recruiters", "competitor": "CodeSignal", "raised": "$87.5M+"})
            ),
            # 9. Low-Latency Architecture Blueprint: Client & STT Layer
            (
                "interview_core",
                "Low-Latency Blueprint: Client App & Real-Time STT Pipeline",
                "Achieves <400ms E2E latency and <$0.12 cost per 45-min session using an Electron/Tauri desktop overlay + mobile PWA companion coupled with Deepgram Nova-2/3 or AssemblyAI WebSocket STT (~$0.19/hr).",
                json.dumps([0.39, 0.67, 0.57, 0.54]),
                json.dumps({"category": "architecture", "component": "STT Pipeline", "e2e_ms": "<400ms"})
            ),
            # 10. Low-Latency Architecture Blueprint: Vector Grounding & Guardrails
            (
                "interview_core",
                "Low-Latency Blueprint: 14ms RAM Cache & 0.25 Provenance Gate",
                "Utilizes a 14ms RAM vector cache and pgvector resume/JD grounding enforced by a fail-closed 0.25 provenance confidence threshold to eliminate hallucinations and verify source citations.",
                json.dumps([0.42, 0.64, 0.60, 0.51]),
                json.dumps({"category": "architecture", "component": "Vector Cache & Guardrails", "latency_ms": 14})
            ),
            # 11. Low-Latency Architecture Blueprint: Dual-Tier LLM Routing
            (
                "interview_core",
                "Low-Latency Blueprint: Dual-Tier LLM Routing Architecture",
                "Optimizes speed and intelligence via dual-tier routing: Groq / Llama-3.3-70B for sub-200ms real-time bullet points and Claude 3.7 Sonnet for advanced coding vision and system design architecture synthesis.",
                json.dumps([0.45, 0.61, 0.63, 0.48]),
                json.dumps({"category": "architecture", "component": "Dual-Tier Routing", "models": "Groq & Claude 3.7"})
            ),
            # 12. Unit Economics & Margins
            (
                "interview_core",
                "Unit Economics & Margin Optimization Roadmap",
                "Delivers 75%–85%+ gross margins, generating $281.6K/mo net profit at 8,000 global subscribers paying $49/mo, with a low $28 customer acquisition cost (CAC) yielding an exceptional 5.28x LTV:CAC ratio.",
                json.dumps([0.48, 0.58, 0.66, 0.45]),
                json.dumps({"category": "unit_economics", "gross_margin": "75%-85%", "net_profit": "$281.6K/mo"})
            ),
            # 13. Localized India UPI Pricing Tiers
            (
                "interview_core",
                "Localized India Pricing: UPI Tiers & Regional Conversion",
                "Features localized Indian UPI payment tiers (₹199 per single pass, ₹599 per mock session, and ₹1,499 unlimited monthly pass) optimized for high-volume adoption across Indian tech talent.",
                json.dumps([0.51, 0.55, 0.69, 0.42]),
                json.dumps({"category": "pricing", "region": "India", "upi_tiers": "₹199 / ₹599 / ₹1,499"})
            ),
            # 14. Post-Hire Churn-Reduction & Retention Roadmap
            (
                "interview_core",
                "Post-Hire Churn-Reduction & B2B University Placement Portal",
                "Solves post-hire churn by extending platform utility into a 90-Day Onboarding & Promotion Copilot, alongside a B2B University Placement Cell Portal for institutional student career placement.",
                json.dumps([0.54, 0.52, 0.72, 0.39]),
                json.dumps({"category": "retention", "feature": "90-Day Onboarding & Placement Portal"})
            ),
            # Legacy & Test Tenants for test compatibility
            (
                "lever_core",
                "Founder Aryan Blourchian & Aerospace Pedigree",
                "Founded by Aryan Blourchian, bringing elite deep-tech expertise from Raytheon optical/satellite space hardware systems and Meta Reality Labs Project Orion AR hardware engineering.",
                json.dumps([0.18, 0.89, 0.35, 0.76]),
                json.dumps({"category": "pedigree", "founder": "Aryan Blourchian"})
            ),
            (
                "optic_kernel",
                "Deterministic Physics-Aware Constraint Kernel",
                "Typed engineering graph and physics constraint propagation kernel.",
                json.dumps([0.78, 0.23, 0.58, 0.92]),
                json.dumps({"category": "physics", "kernel": "constraint_propagation"})
            ),
            (
                "aerospace_bids",
                "$161M Aerospace 2025 Bid-and-Proposal Pain Point",
                "Addresses complex hardware proposals and cost lock-in.",
                json.dumps([0.31, 0.64, 0.82, 0.46]),
                json.dumps({"category": "bids", "contract": "Aerospace $161M"})
            ),
            (
                "agentpress",
                "AgentPress Vector Knowledge Telemetry & RAG",
                "High-performance vector knowledge telemetry and caching index for AgentPress workflows.",
                json.dumps([0.25, 0.85, 0.40, 0.70]),
                json.dumps({"category": "agentpress", "telemetry": "active"})
            ),
            (
                "timple_ai",
                "Timple AI Enterprise Resource Optimization Core",
                "Enterprise resource optimization and high-speed knowledge retrieval index.",
                json.dumps([0.30, 0.80, 0.50, 0.65]),
                json.dumps({"category": "timple_ai", "enterprise": "optimization"})
            )
        ]
        
        cursor.executemany("""
            INSERT INTO knowledge_chunks (tenant_id, title, content, embedding, metadata)
            VALUES (?, ?, ?, ?, ?)
        """, seed_chunks)
        conn.commit()
    conn.close()

def fetch_chunks_for_tenant(tenant_id: str) -> List[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    # Enforce strict row-level tenant isolation: WHERE tenant_id = ?
    cursor.execute("""
        SELECT id, tenant_id, title, content, embedding, metadata
        FROM knowledge_chunks
        WHERE tenant_id = ?
    """, (tenant_id.lower().strip(),))
    rows = cursor.fetchall()
    conn.close()
    
    results = []
    for r in rows:
        emb = []
        try:
            if r["embedding"]:
                emb = json.loads(r["embedding"])
        except Exception:
            emb = []
            
        meta = {}
        try:
            if r["metadata"]:
                meta = json.loads(r["metadata"])
        except Exception:
            meta = {}
            
        results.append({
            "chunk_id": r["id"],
            "tenant_id": r["tenant_id"],
            "title": r["title"],
            "content": r["content"],
            "embedding": emb,
            "metadata": meta
        })
    return results
