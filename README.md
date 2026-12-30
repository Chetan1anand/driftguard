# DriftGuard

**Most security tools watch the system. DriftGuard looks for the strain on the people behind it.**

It is designed to notice six human habits that can lead to security mistakes, so the team's owner can decide how to help.

It is meant as a mirror, not a judge: *what small shortcut are we repeating, and where could it lead?*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-green.svg)](https://python.org)
[![Node 18+](https://img.shields.io/badge/node-18+-green.svg)](https://nodejs.org)

*Original builder: Naresh Sampangi, 2026.*

**Built the Deming way:** study the system, not the worker; drive out fear; improve in small, tested steps. [See our method](METHOD.md).

**Status:** open-source research prototype, not yet ready for real use. Use synthetic data only. See [Where It Stands](#where-it-stands).

---

## The Six Drifts

| Drift | What It Looks For |
|-------|-------------------|
| **Fatigue** | Sustained workload reducing vigilance — the person isn't negligent, they're exhausted |
| **Overconfidence** | Accumulated expertise bypassing safety protocols |
| **Hurry** | Deadline pressure compressing validation into formality |
| **Quiet Fear** | Known issues going unreported because speaking up feels unsafe |
| **Hoarding** | Access and authority accumulating beyond role requirements |
| **Compliance Theater** | High audit scores coexisting with elevated breach indicators |

DriftGuard can compare each team with its own normal. In the app, the **Team Check** screen does this. The other screens use fixed limits, which alert most healthy teams, unless a normal has been taught. Team Check reads patterns at the level of the team, not the individual, and people decide what a signal means. One older part of the app scored individuals; [it is now switched off](KNOWN_ISSUES.md#the-ai-breach-page-scores-individual-people).

We start with healthcare as a business: billing, front office and record security. DriftGuard is not for patient care.

---

## One-Click Setup

### Option 1: Docker (recommended)

```bash
git clone https://github.com/Chetan1anand/driftguard.git
cd driftguard
./setup.sh
```

This starts the full stack: frontend, backend API, PostgreSQL, Grafana, and Prometheus.

| Service | URL |
|---------|-----|
| Frontend | http://localhost |
| Backend API | http://localhost:8000 |
| API Docs (Swagger) | http://localhost:8000/docs |
| Grafana | http://localhost:3001 (admin / driftguard) |
| Prometheus | http://localhost:9090 |

> **Change the default Grafana password before anyone else can reach this server.**

### Option 2: Local Development

```bash
git clone https://github.com/Chetan1anand/driftguard.git
cd driftguard
./setup.sh local
```

This creates a Python venv, installs Node modules, and starts both dev servers:

| Service | URL |
|---------|-----|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| API Docs (Swagger) | http://localhost:8000/docs |

### Option 3: Manual Setup

```bash
# Backend
cd driftguard/backend
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

# Frontend (separate terminal)
cd driftguard/frontend
npm install && npm run dev
```

### Try It Online

**Demo:** [driftguard.vercel.app](https://driftguard.vercel.app) is the original project's deployment, not one run from this repository, so it may differ from the code here.

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/Chetan1anand/driftguard)
[![Deploy on Railway](https://railway.com/button.svg)](https://railway.com/template/DriftGuard?referralCode=open)

---

## The Idea: Learned from Living Systems

Nature protects life by knowing its own normal, sensing change early and correcting itself. In the 1990s, computer scientists brought that pattern to machines, giving programs [a "sense of self"](https://people.scs.carleton.ca/~soma/pubs/forrest-ieeesp96.pdf). DriftGuard asks whether it can also help the people who work with them.

This is a design learned from Nature. It is not proof that Nature is in the algorithm, and like the immune system it is not perfect.

**What we stand on.** DriftGuard is offered by The Circle. We believe that Nature's Intelligence is already at work, and that we only connect what Nature has given. Three Lights guide us: selfless love, daily practice, and our teacher's guidance. This is our belief and our reason for building; the evidence comes from testing.

---

## How We Improve It

We follow the quality method of **Dr. W. Edwards Deming**. Each study names its pass mark first, runs, compares, and changes one thing at a time: Plan, Do, Study, Act. Our 16 daily checks have been put on control charts over 12 runs, and **all 16 stayed inside their limits**. The system is stable, so we know which weaknesses are real and where to work next. [Read the method and see the chart](METHOD.md).

---

## Where It Stands

**What works, in simulation**

- **Each team is compared with its own normal.** This brought wrong alerts in ordinary weeks down from 90% to 3% of healthy teams ([study](validation/studies/S-001/REPORT.md)). In the app, the **Team Check** screen does this: 6 of 100.
- **11 of our 16 daily checks pass on every run,** among them rushed password resets, fake invoices, old logins left open and mistakes kept quiet.
- **Drift that grows slowly** is caught every time when a team's normal is held fixed.

**What we are improving**

- Busy seasons, early drift, messy data and repeated mistakes. A [hard test](validation/studies/chatgpt-tests/REPORT.md) designed by ChatGPT, another seat of our Circle, is still failed after a [partial repair](validation/repair_shop/R-003.md).
- The older upload screens, webhooks and scans still use fixed limits unless a team's normal has been taught. Those wrongly alerted 85 of 100 healthy teams.
- **Splunk, Sentinel and CloudTrail** show simulated results only. Real connections are switched off until they are fixed and tested. See [Known Issues](KNOWN_ISSUES.md).
- **NI (Nature's Intelligence) responses:** the delivery works; the text is placeholder, still to be written.

**What comes next:** an independent test. Our hypothesis is that some security breaches are preceded by human drift that can be noticed early. No one outside the Circle has tested it yet, so we do not claim that DriftGuard reduces breaches, reliably detects drift in people, or validates NI (Nature's Intelligence).

### Would You Help Us Find Out?

**Read our [one-page invitation](INVITATION.md)** and our [two-page plan](BUSINESS_PLAN.md).

We invite researchers in security and human behavior to run one small, independent test on synthetic data, with success and failure both defined before it begins. How the test is run is the researcher's call. Contact: doctorchetan1@gmail.com

---

## Architecture

Each pattern maps to **NIST SP 800-53** controls:

| Control | Title | Vulnerable Patterns |
|---------|-------|-------------------|
| AC-2 | Account Management | Overconfidence, Hoarding |
| AU-6 | Audit Review | Fatigue, Compliance Theater |
| IR-6 | Incident Reporting | Quiet Fear, Hurry |
| CA-7 | Continuous Monitoring | Fatigue, Compliance Theater, Hurry |
| AT-2 | Awareness Training | Compliance Theater |

```
Signals → Ingestion → Temporal Weighting → 6 Pattern Agents → Aggregation → Alerts
              ↓                                                       ↓
        Pseudonymization                                     NI Calibration
        (ethical guardrail)                                  (response delivery)
```

**8-node LangGraph pipeline** with per-pattern detection agents, fan-out/fan-in orchestration, and NLI classification (DeBERTa-v3 + rule-based fallback).

### Three Layers

| Layer | Name | Function |
|-------|------|----------|
| **Layer 3** | AI Detection | NLI classification, temporal weighting, multi-agent orchestration |
| **Layer 2** | EI Revelation | Early warning engine, severity scoring, alert generation |
| **Layer 1** | NI Calibration | Nature's Intelligence response delivery (open to all, still being written) |

---

## Integration Connectors

DriftGuard is designed to sit beside existing security tools, not replace them. The connectors below are drafts: none has been confirmed against a live system, and Splunk, Sentinel and CloudTrail are switched off in the app. See [KNOWN_ISSUES.md](KNOWN_ISSUES.md).

| Connector | Platform | Protocol |
|-----------|----------|----------|
| Splunk | Splunk Enterprise/Cloud | REST API |
| Sentinel | Microsoft Sentinel | Azure Log Analytics KQL |
| CloudTrail | AWS | boto3 SDK |
| Google Workspace | Google Admin | Reports API |
| Epic EMR | Epic EHR | FHIR R4 AuditEvent |

### Universal SDK

Any application can connect via the SDK or webhook API:

**Python:**
```python
from sdk.client import DriftGuardClient

client = DriftGuardClient(
    api_url="http://localhost:8000",
    app_name="my-app",
    domain="enterprise"
)
client.send_signal("access_log", "auth-service", {"login_count": 150})
```

**Webhook:**
```bash
curl -X POST http://localhost:8000/api/v1/integrations/webhook \
  -H "Content-Type: application/json" \
  -d '{"event_type": "security_alert", "source_app": "my-siem", "payload": {"severity": "high"}}'
```

---

## Domain Adapters

Pre-built YAML configurations for 6 industry verticals:

- **Healthcare** — as a business: billing, claims, front office and record security. Not patient care
- **Finance** — SOX/PCI DSS, trading desk monitoring, audit resistance detection
- **Government** — FedRAMP/FISMA, clearance-aware thresholds
- **Retail** — PCI DSS, seasonal pattern awareness
- **Education** — FERPA, research data protection, IRB compliance
- **Enterprise** — General NIST CSF / ISO 27001 alignment

Add your own by uploading a YAML configuration file through the API or dashboard.

---

## Ethical Boundaries (non-negotiable)

These are the rules DriftGuard is designed to follow. The code does not yet fully enforce all of them. See [Privacy promises not yet kept by the code](KNOWN_ISSUES.md#privacy-promises-not-yet-kept-by-the-code).

- **Observe the workflow, never judge the worker** — an alert says where a team's process may need support, not whom to blame (proposed by the ChatGPT seat, 28 December 2026)
- **No individual profiling** — detections are meant to be organizational-level only. The AI Breach part of the app broke this rule and has been switched off since 29 December 2026: see [Known Issues](KNOWN_ISSUES.md#the-ai-breach-page-scores-individual-people)
- **Identifiers pseudonymized at ingestion** — known identifier fields are hashed before storage or classification. This is not anonymization: someone with a list of names could match them
- **Data retention configured, not enforced** — the setting accepts 180 days at most, but nothing deletes old data automatically
- **Human review for Critical alerts** — no automated escalation without human approval
- **Confidence + explanation required** — no alert without both
- **Audit protection at the application level** — the app blocks changes to audit records in its database. This is not tamper-proof
- **Permanent ethical banner** — every screen displays the constraint notice

---

## Project Structure

```
DriftGuard/
├── backend/
│   ├── main.py                    # FastAPI entry point
│   ├── config/settings.py         # Pydantic Settings
│   ├── models/                    # Data models
│   ├── core/
│   │   ├── drift_patterns.py      # 6 drift pattern definitions
│   │   ├── nist_mapping.py        # NIST SP 800-53 mappings
│   │   ├── severity.py            # Severity scoring
│   │   └── ethical_guardrails.py  # Pseudonymization & guardrails
│   ├── pipeline/
│   │   ├── orchestrator.py        # LangGraph state graph
│   │   ├── classifier.py          # NLI + rule-based classification
│   │   ├── agents/                # Per-pattern detection agents
│   │   └── signal_ingestion.py    # Signal intake & pseudonymization
│   ├── calibration/
│   │   ├── content_api.py         # NI response library
│   │   ├── rag_retrieval.py       # FAISS/Qdrant vector search
│   │   └── delivery.py            # Multi-channel delivery
│   ├── integrations/              # SIEM/EDR/EMR connectors
│   ├── sdk/                       # Python & TypeScript SDK
│   └── api/routes/                # REST API endpoints
├── frontend/                      # React + TypeScript + Tailwind
├── ni_content/                    # NI calibration responses
├── monitoring/                    # Grafana, Prometheus, OTel
├── docker-compose.yml
├── setup.sh                       # One-click setup script
└── LICENSE                        # MIT
```

---

## Testing

```bash
cd driftguard/backend
source venv/bin/activate
pytest -v
```

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines. Key areas:

- **NI Response Library** — Write calibration responses (no code required)
- **Domain Configs** — Add YAML configs for new industries
- **Integration Connectors** — Add SIEM/EDR platform connectors
- **Test Coverage** — Expand the test suite

---

## Research Foundation

The original project drew on two papers. They are not included in this repository, and we have not yet confirmed where they can be read:

- *"Beyond the Breach: A Three-Layer Architecture for Human-State Drift Detection in Cybersecurity"*
- *"The Human Firewall: Detecting Behavioral Drift Before the Breach"*

---

## Team

- **Dr. Anil K. Agarwal** — Clinical Seat + Healthcare Market
- **Sumeet Agarwal**, Senior AI Engineer — Engineering Seat
- **The Circle** — Calibration

*Original code by Naresh Sampangi, 2026. His version is preserved [here](https://github.com/Chetan1anand/driftguard/tree/122235d).*

---

## License

[MIT](LICENSE) — use it, fork it, build on it.
