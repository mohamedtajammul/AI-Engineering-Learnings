# Day 02 – Types of Machine Learning

## 1. Supervised Learning

Learning from labelled data containing inputs and their correct outputs.

Examples:
- Fraud detection
- Spam detection
- Customer churn prediction

### Types

**Classification:** Predicts categories or classes.

Examples: Fraud/Legitimate, Spam/Not Spam.

**Regression:** Predicts continuous numerical values.

Examples: House prices, revenue, API cost prediction.

## 2. Unsupervised Learning

Learns patterns and structures from unlabelled data.

Examples:
- Customer segmentation
- Document grouping
- Anomaly detection

**Clustering:** Groups similar data points together.

Popular algorithm: K-Means.

## 3. Reinforcement Learning

An agent learns through interactions with an environment and receives rewards or penalties.

Components:
- Agent
- Environment
- Action
- Reward

Applications:
- Robotics
- Game-playing AI
- RLHF in LLM development

## 4. Important Differences

| Approach | Training Signal | Typical Task |
|---|---|---|
| Supervised | Labels | Classification / Regression |
| Unsupervised | Data structure | Clustering |
| Reinforcement | Rewards | Sequential decision-making |

## 5. AI Engineering Connections

- Fraud detection → Classification
- LLM API cost prediction → Regression
- Semantic document grouping → Clustering
- RLHF → Reinforcement Learning
- Document embeddings → Vector representations

## Key Takeaway

The choice of ML approach depends on the problem, the available data and the type of output required.