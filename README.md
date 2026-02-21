# Near Real-Time Detection of Hate Speech, Misinformation & Bots on Reddit (India-Focused)

**Presented By:**  
**Alpha Group 8**  
*LLM-Powered AI Pipeline with AWS Hate Speech detection*

---

## 🎨 Project Presentation
Detailed visual architecture and overview can be found in our project presentation:
**[View AWS Project Presentation on Canva](https://www.canva.com/design/DAGpf9vwl3c/Cdty4iv1ewZiUe4e7jKy8A/edit)**

---

## Context: Significance During Operation Sindoor (May 2025)
This project gained critical significance during **Operation Sindoor**, a high-intensity Indo-Pak military conflict in May 2025. This period was characterized by an unprecedented "Information War," where social media—particularly Reddit—became a primary battleground for:
- **State-Sponsored Disinformation**: Massive campaigns involving fake profiles and deepfakes to influence public sentiment and spread military misinformation.
- **Narrative Flooding**: Coordinated bot networks amplified divisive communal rhetoric, leading to a surge in Islamophobia and real-world security threats.
- **Viral Harm**: Harmful narratives seeded on subreddits like r/IndiaSpeaks and r/unitedstatesofindia moved from fringe to mainstream in minutes, demanding a **near real-time monitoring ecosystem** rather than delayed post-hoc analysis.

This framework was specifically designed to handle such high-stakes environments, where the speed of detection directly impacts the containment of systemic harm.

## 1️⃣ Research Motivation
Online hate speech does not emerge in isolation—it follows a progression: **Narrative Seeding → Viral Amplification → Normalization leading to Real-World Harm.**
Most existing systems focus only on post-level classification, ignoring virality dynamics, coordinated bot amplification, and targeted community analysis. This work proposes a **multi-stage harm monitoring pipeline** that captures content risk, engagement risk, behavioral risk, and structural risk.

## 2️⃣ Problem Statement
The goal is to design a scalable, real-time, cloud-native framework capable of:
- Detecting harmful posts and measuring virality risk.
- Classifying comment-level hate speech using stacked ensembles.
- Detecting bot amplification and identifying targeted communities.
- **Infrastructure**: Fully deployed on AWS.

## 3️⃣ Proposed Multi-Stage Framework

### 🔹 Stage 1: LLM-Based Harmful Post Detection
Early detection of controversial content using real-time Reddit API ingestion + LLM-based contextual classification with India-focused sociopolitical awareness.

### 🔹 Stage 2: Virality-Aware Escalation
Determines whether harmful content has significant amplification potential based on engagement velocity, comment growth rate, and subreddit propagation.

### 🔹 Stage 3: Comment-Level Hate Speech Classification
Uses a **Stacked ensemble classifier** (Base: LR, SVM, RF; Meta-learner: LR) on the HASOC dataset to capture conversational escalation.

### 🔹 Stage 4: Behavioral & Targeted Harm Analysis
- **Human vs Bot Detection**: Rule-based behavioral profiling (account age, karma, frequency).
- **Targeted Group Identification**: NRC Emotion Lexicon + Unsupervised clustering to detect targeted groups and dominant emotional tones.

## 4️⃣ AWS Cloud-Native Implementation
- **Amazon S3**: Data Lake for persistent storage.
- **AWS Lambda**: Serverless ingestion and orchestration.
- **SageMaker / Bedrock**: LLM and ML model inference.
- **AWS Glue + Crawler**: Schema management and data cataloging.
- **Amazon Athena**: Query engine for ad-hoc analysis.
- **Amazon QuickSight**: Visualization and metrics dashboard.

## 5️⃣ Analytical Dashboard Insights
Provides operational intelligence including:
- Total posts and Harmful post volume (24h window).
- Toxic comment ratios and suspected bot activity.
- Hate speech vs. Karma levels and engagement trends over time.

## 6️⃣ Key Research Contributions
1. **Multi-Level Harm Detection**: Post, comment, user, and network levels.
2. **Virality-Aware Risk Modeling**: Integrates engagement dynamics.
3. **Bot Amplification Detection**: Identifies structural manipulation.
4. **Targeted Group Clustering**: Moves beyond detection into specialized intelligence.

## 7️⃣ Research Honesty & Limitations
- Rule-based bot detection requires frequent updates for sophisticated actors.
- NRC lexicon might miss nuances in multilingual Indian languages.
- Sarcasm detection remains a significant technical challenge.

## 🎓 Research Abstract
We propose a multi-stage, virality-aware, cloud-native framework for near real-time detection of hate speech, misinformation, and coordinated bot amplification on Reddit. Deployed fully on AWS, the architecture enables scalable, real-time harm monitoring and actionable intelligence generation.

---

## 📂 Project Structure

```bash
├── AWSwork/                    # AWS Demo (Video) & Original ZIPs
├── data/                       # Dataset snapshots
├── docs/                       # Project documentation
│   ├── concepts/               # High-level architecture (Project_Idea.pdf)
│   ├── presentations/          # Visual slide decks (Presentation.pdf)
│   └── stages/                 # Stage descriptions & Classifier logic
├── notebooks/                  # Model training and analysis
│   └── pipeline.ipynb          # Core ML pipeline
├── src/                        # Source code
│   └── aws/                    # AWS Cloud-Native implementation
│       ├── run_athena_queries/ # Lambda: Automated metrics extraction
│       └── trigger_glue_crawler/# Lambda: Data cataloging orchestration
└── README.md                   # Project overview
```

---

### Team Members:
- **Aruni Saxena**
- **Deepanshi Acharya**
- **Paarth Patel**
- **Yashrajsinh Chudasama**

---
*Developed as part of the DAIICT VAC program.*
