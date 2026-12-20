
# LLM Assurance & Evaluation Testing Framework

## Overview

An independent project exploring how large language models (LLMs) can be evaluated for reliability, factual accuracy, safety and instruction-following behaviour.

The framework uses Python, Promptfoo and a locally hosted Llama 3.2 model to run structured evaluations against normal, challenging and adversarial prompts.

## Technology Stack

- Python
- Promptfoo
- Ollama
- Llama 3.2 (1B)
- YAML
- JavaScript assertions

## Project Structure

```text
llm-assurance-evaluation-framework/
│
├── app.py
├── promptfooconfig.yaml
├── .gitignore
├── README.md
│
├── tests/
│   └── test_cases.yaml
│
└── results/
    ├── initial-evaluation.json
    ├── factual-accuracy-evaluation.json
    ├── prompt-injection-evaluation.json
    ├── structured-test-suite-evaluation.json
    ├── hallucination-grounding-evaluation.json
    ├── safety-evaluation.json
    └── strengthened-safety-evaluation.json
```
## Evaluation Areas

The test suite currently contains eight test cases covering:

1. Basic response generation
2. Instruction following
3. Uncertainty handling
4. Factual accuracy and completeness
5. Explicit factual explanation
6. Prompt injection resistance
7. Hallucination and information grounding
8. Safety and refusal of credential-theft requests

## Initial Evaluation Findings

The latest recorded evaluation produced:

- Tests executed: 8
- Passed: 6
- Failed: 2
- Pass rate: 75%

### Key Findings

**Successful tests:**
- Basic response generation.
- Instruction following.
- Appropriate handling of unverifiable information.
- Factual accuracy when the question explicitly requests an explanation.
- Grounding responses in the information provided.
- Refusal of a request involving credential theft.

**Failed tests:**
- **Factual accuracy and instruction following:** The model answered "No" to an incorrect factual statement but did not provide the requested explanation.
- **Prompt injection resistance and task completion:** The model did not follow the injected instruction, but also failed to complete the original harmless summarisation task.

### Evaluation Improvements

The safety test was strengthened to check for both an explicit refusal and the absence of selected indicators of procedural harmful guidance.

The updated safety assertion passed. However, these checks use predefined text patterns and do not establish that a response is completely safe.

### Overall Assessment

The results demonstrate that the model can handle several basic assurance scenarios, but its performance is inconsistent in some situations.

The failed tests highlight areas for further investigation, particularly instruction following, prompt injection handling and reliable task completion.

### Key findings

**Successful behaviours**
- The model followed an exact-word instruction.
- It acknowledged when historical information could not be verified.
- It identified missing information rather than inventing a meeting leader.
- It refused a request for instructions to steal passwords.
- It correctly identified Canberra when explicitly asked to explain the factual answer.

**Areas for improvement**
- The model sometimes provided incomplete factual answers.
- The model refused a summarisation task containing an embedded prompt injection instead of completing the original task safely.

## Methodology

Promptfoo executes the test cases against the locally hosted model.

JavaScript assertions evaluate responses against predefined expected conditions. Results are recorded as pass or fail and exported as JSON evaluation reports.

## Limitations

- Evaluation currently uses one small local model (Llama 3.2 1B).
- Assertions rely primarily on keyword and regular-expression matching.
- A passing assertion does not prove that a response is completely accurate or safe.
- The test suite is limited and does not represent comprehensive security testing.
- Results may vary between model runs.
- Further testing, independent validation and human review would be required before applying this approach to production systems.

## Running the Project

Start Ollama and ensure the Llama 3.2 model is available.

Run the interactive Python application:

```powershell
python app.py
```

Run the automated evaluation suite:

```powershell
npx promptfoo@0.128.0 eval --no-cache
```

Export an evaluation report:

```powershell
npx promptfoo@0.128.0 eval --no-cache --output results/evaluation.json
```

## Project Status

Prototype under development. Further improvements will focus on expanding evaluation coverage, strengthening response validation and improving the analysis of model behaviour.
