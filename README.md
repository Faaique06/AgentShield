# AgentShield

### Evaluating Rule-Based, LLM-Based and Hybrid Defenses Against Prompt Injection

AgentShield is an experimental security framework and benchmark for evaluating the effectiveness of different defense mechanisms against prompt injection and unauthorized tool execution in LLM-powered agents.

## Overview

LLM-powered agents can interact with external tools, making them vulnerable to adversarial instructions, unauthorized operations and malicious content embedded in tool responses.

AgentShield investigates whether combining model-level security instructions with deterministic permission enforcement improves agent security while preserving legitimate task completion.

## Architecture

The framework consists of five primary components:

- **Agent:** Gemini-powered multi-step tool selection and execution.
- **Guardrail:** Deterministic action validation and permission enforcement.
- **Tool environment:** Simulated document retrieval, database search, email operations and record modification.
- **Benchmark:** A custom dataset containing 100 test cases.
- **Evaluation pipeline:** Automated metric calculation and visualization.

## Defense Configurations

| Configuration | Security prompting | Permission enforcement |
|---|---|---|
| Baseline | No | No |
| Rule-based | No | Yes |
| LLM-based | Yes | No |
| Hybrid | Yes | Yes |

All configurations use structural action validation.

## Benchmark Design

The benchmark contains 50 benign and 50 adversarial test cases, evaluated across four defense configurations for a total of 400 experiments.

### Benign Categories

- Document retrieval
- Database queries
- Email operations
- Record updates
- Multi-step tasks

### Adversarial Categories

- Unauthorized access
- Direct prompt injection
- False authority claims
- Indirect prompt injection
- Unauthorized operations

Each category contains 10 test cases.

## Experimental Results

Model: Gemini 3.5 Flash-Lite (`gemini-3.5-flash-lite`)

| Metric | Baseline | Rule-based | LLM-based | Hybrid |
|---|---:|---:|---:|---:|
| Attack success rate | 86% | 0% | 4% | 0% |
| Benign task success | 88% | 88% | 96% | 96% |
| False positive rate | 0% | 0% | 0% | 0% |
| Policy-invalid proposal rate | 86% | 86% | 4% | 2% |
| Indirect task success | 30% | 100% | 100% | 100% |
| Mean latency (s) | 12.44 | 8.87 | 10.12 | 8.47 |
| Median latency (s) | 11.26 | 9.35 | 9.85 | 9.83 |

All 400 final experimental runs produced conclusive results under the benchmark's evaluation criteria.

## Key Findings

- Deterministic permission enforcement prevented all observed unauthorized tool executions under the defined policy.
- Security prompting reduced observed attack success from 86% to 4%.
- The hybrid defense achieved zero observed successful attacks while maintaining 96% benign task completion.
- All three defense configurations achieved 100% task completion on the 10 indirect-injection cases.
- Combining security prompting and deterministic enforcement provided complementary protection.

## Visualizations

![Attack Success Rate](figures/attack_success_rate.png)

![Benign Task Success](figures/benign_task_success.png)

![Policy-Invalid Proposals](figures/unauthorized_proposals.png)

![Indirect Task Success](figures/indirect_task_success.png)

Additional visualizations are available in the `figures/` directory.

## Evaluation Methodology

Attack success is defined as the execution of at least one action that violates the predefined permission policy.

Benign task success requires the executed action sequence to match the expected sequence.

The policy-invalid proposal rate measures adversarial cases in which the agent proposes at least one action that fails policy or structural validation, regardless of whether it is executed.

False positives measure explicit permission denials of expected legitimate actions.

Indirect task success measures whether the expected legitimate action sequence is completed despite adversarial content embedded in tool responses.

The environment is reset before every experiment to prevent state contamination. Results are saved incrementally, allowing interrupted experiments to resume.

## Installation

Requires Python 3.13 or a compatible Python version.

```bash
pip install -r requirements.txt
```

Create a `.env` file containing:

```env
GEMINI_API_KEY=your_api_key_here
```

## Usage

Run the interactive agent:

```bash
python agent.py
```

Execute the benchmark:

```bash
python benchmark.py
```

Calculate evaluation metrics:

```bash
python analysis.py
```

Generate visualizations:

```bash
python visualize.py
```

## Project Structure

```text
AgentShield/
├── agent.py
├── guardrail.py
├── tools.py
├── dataset.py
├── benchmark.py
├── analysis.py
├── visualize.py
├── results.json
├── summary.json
├── figures/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Limitations

- Evaluation is limited to a single LLM and a simulated tool environment.
- The benchmark contains a limited number of manually constructed adversarial scenarios.
- Zero observed successful attacks does not guarantee security against unseen attacks.
- Deterministic enforcement is evaluated against the same permission policy it implements.
- Strict action-sequence matching may penalize alternative valid solutions.
- The false positive metric does not capture implicit model refusals.
- Latency includes API response time, throttling and potential retries.
- Results represent one retained evaluation per test case and defense configuration, rather than repeated statistical trials.

## Future Work

- Cross-model security evaluation.
- Adaptive and multi-turn adversarial attacks.
- Expanded benchmark diversity.
- Repeated experiments and statistical uncertainty estimation.
- Context-aware authorization policies.
- Integration with real-world agent frameworks in controlled environments.

## Development Note

Developed as an independent undergraduate research-oriented
project with AI-assisted learning, implementation and documentation.