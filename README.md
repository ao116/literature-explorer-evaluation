# LiteratureExplorer Evaluation

AI Engineering — IC00BD87-3002  
University of Oulu — Assignment 2

**Author:** Alireza Orouji  
**Student ID:** 2610736

## 1. Project overview

This project evaluates LiteratureExplorer, a retrieval-augmented generation (RAG) system designed to answer questions about scientific papers in AI Engineering.

The evaluation focuses on two aspects:

- **RAG output quality:** retrieval quality, faithfulness, factual correctness, answer relevancy and abstention.
- **System performance:** document coverage, latency, token usage, paraphrase robustness and API error handling.

The project also investigates the reliability of LLM-based evaluation by comparing two judges and analyzing individual failure cases.

All experiments were conducted through the API using a black-box evaluation approach.

## 2. Project structure

```text
literature-explorer-evaluation/
├── data/
│   ├── reviewed_test_set.json
│   ├── review_results.csv
│   └── review_report.md
├── src/
│   ├── config.py
│   ├── api_client.py
│   ├── cache.py
│   ├── judge_client.py
│   ├── embedding_client.py
│   ├── evaluate.py
│   ├── batch_evaluate.py
│   ├── analyze_results.py
│   ├── document_coverage.py
│   ├── paraphrase_analysis.py
│   ├── system_tests.py
│   ├── inspect_results.py
│   ├── judge_comparison.py
│   ├── analyze_judge_comparison.py
│   ├── debug_factual_correctness.py
│   └── explain_judgment.py
├── tests/
├── results/
│   ├── cache/
│   ├── evaluations/
│   ├── analysis/
│   ├── system_tests/
│   ├── judge_comparison/
│   └── judge_diagnostics/
├── report/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 3. Installation

The project was developed using Python 3.13.2 and Ragas 0.4.4.

Clone the repository:

```bash
git clone https://github.com/ao116/literature-explorer-evaluation.git
cd literature-explorer-evaluation
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

All commands in this README should be executed from the project root.

## 4. Environment configuration

API credentials are required only when making new requests to LiteratureExplorer or the evaluation models.

Create a local environment file:

```bash
cp .env.example .env
```

Configure the following environment variables:

```dotenv
LITERATURE_API_URL=
LITERATURE_API_KEY=
LEHMUS_API_URL=
LEHMUS_API_KEY=
LEHMUS_SMALL_MODEL=
LEHMUS_LARGE_MODEL=
LEHMUS_EMBEDDING_MODEL=
```

Use the API credentials and model identifiers provided in the assignment instructions.

Access to Lehmus requires the University of Oulu network or VPN.

The `.env` file is excluded from version control. API credentials and private endpoint URLs must not be committed to the repository.

## 5. Evaluation dataset

The final dataset is stored in:

`data/reviewed_test_set.json`

It contains 50 questions based on 20 scientific papers from the LiteratureExplorer document collection.

| Question type | Number |
|---|---:|
| Simple factual | 15 |
| Detailed technical | 10 |
| Multi-document | 10 |
| Paraphrased | 5 |
| Unanswerable | 5 |
| False premise | 5 |
| Total | 50 |

The dataset was generated with AI assistance and reviewed in a separate AI-assisted verification process using the original scientific papers.

Each question includes an identifier, question type, reference answer, expected source documents and supporting evidence. Paraphrased questions also include a reference to their original question.

The dataset review results are available in `data/review_results.csv` and `data/review_report.md`.

## 6. Evaluation methodology

### RAG metrics

Five Ragas metrics were applied to 45 questions:

- **Faithfulness:** whether generated claims are supported by the retrieved contexts.
- **Context Precision:** whether relevant passages are ranked ahead of irrelevant passages.
- **Context Recall:** whether the retrieved contexts support the reference answer.
- **Answer Relevancy:** whether the generated answer addresses the question.
- **Factual Correctness:** claim-level comparison between the generated answer and the reference answer.

The five unanswerable questions were evaluated using a custom binary Abstention Correctness metric.

### Evaluation models

- Main judge: Gemma 4 26B.
- Second judge: GPT-OSS 120B.
- Embeddings: the Lehmus embedding model provided in the assignment.

### System-level evaluation

The system was also evaluated through:

- Expected source document coverage.
- Response latency.
- Reported token consumption.
- Paraphrase robustness across five matched question pairs.
- API error handling and reproducibility of unexpected errors.

## 7. Reproducing existing results

The raw API responses and evaluation results are stored in the `results/` directory.

The following analysis commands use existing results and do not require new API requests.

### Overall and category-level results

```bash
python -m src.analyze_results
```

Generates overall metric statistics, category-level results, latency statistics and token usage statistics.

### Document coverage

```bash
python -m src.document_coverage
```

Compares expected source documents with the documents returned by LiteratureExplorer.

### Paraphrase robustness

```bash
python -m src.paraphrase_analysis
```

Compares retrieved document sets and evaluation scores across five original/paraphrased question pairs.

### Judge comparison

```bash
python -m src.analyze_judge_comparison
```

Calculates agreement, score differences and repeated-evaluation stability using the saved judge results.

### Inspecting individual failures

```bash
python -m src.inspect_results Q005 Q021 Q026 Q048
```

Displays the questions, reference answers, generated answers, retrieved passages and evaluation scores.

The generated analysis files are stored in `results/analysis/`.

## 8. Running new evaluations

This section requires valid API credentials.

### Run the complete evaluation

```bash
python -m src.batch_evaluate
```

### Run a small test

```bash
python -m src.batch_evaluate --limit 3
```

### Evaluate a specific question category

```bash
python -m src.batch_evaluate --question-type multi_document
```

### Specify a dataset

```bash
python -m src.batch_evaluate --dataset data/reviewed_test_set.json
```

The evaluation pipeline uses cached API responses and evaluation results whenever available. This avoids unnecessary API requests and ensures that different judges evaluate the same generated answers.

### API error handling

```bash
python -m src.system_tests
```

Tests valid and invalid request structures.

To repeat the unexpected error cases:

```bash
python -c "from src.system_tests import test_error_reproducibility; test_error_reproducibility()"
```

These commands make live API requests.

### Compare evaluation judges

```bash
python -m src.judge_comparison --include-repeats
```

Compares Gemma and GPT-OSS on ten selected questions and repeats selected Gemma evaluations to investigate stability.

### Investigate individual metric judgments

```bash
python -m src.debug_factual_correctness
```

Investigates claim decomposition and verification for Q001.

```bash
python -m src.explain_judgment
```

Generates additional explanations for selected metric disagreements and potentially misleading scores.

These explanations are fresh diagnostic judgments rather than recovered reasoning from the original evaluations.

## 9. Results and reproducibility

| Directory | Contents |
|---|---|
| `results/cache/` | Raw LiteratureExplorer responses, retrieved contexts, latency and token usage |
| `results/evaluations/` | Question-level evaluation results |
| `results/analysis/` | Aggregated statistics and qualitative inspections |
| `results/system_tests/` | API error-handling results |
| `results/judge_comparison/` | Evaluation results from both judges |
| `results/judge_diagnostics/` | Additional claim-level and passage-level investigations |

Cached responses are identified using hashes of the questions. Evaluation results are identified using hashes that include the dataset item, raw response, evaluation configuration and model information.

The judge output-token limit was increased to 4,096 to complete the evaluation of Q028 after an incomplete-output error. Previously completed evaluations were retained.

The original evaluation scores are preserved even when subsequent diagnostic evaluations produce different results.

Reproducing the analysis from cached results should produce the same statistics. Fresh API requests and LLM evaluations may produce different answers or scores because of model variability.

## 10. Key findings

- High document coverage does not guarantee that the passages needed to answer a technical question are retrieved.
- Duplicate contexts can occupy retrieval positions and reduce the diversity of available evidence.
- The generation model sometimes fails to correct false premises even when sufficient evidence is retrieved.
- Automated evaluation metrics can produce misleading scores, including for correct answers.
- Invalid request structures sometimes return HTTP 502 instead of appropriate 4xx client errors.
- Sequential response latency is promising, but improving answer reliability should be the main development priority.

The complete discussion, supporting evidence and prioritized recommendations are available in the evaluation report in `report/`.

## 11. Limitations

The evaluation is based on 50 questions and 20 scientific papers. The judge comparison and paraphrase experiments use relatively small samples.

Human evaluation was outside the scope of the assignment. Therefore, agreement between automated judges does not necessarily establish the correctness of their judgments.

Since LiteratureExplorer was evaluated as a black-box system, the internal causes of observed failures cannot be confirmed.

Latency measurements were collected under sequential testing and do not establish performance under concurrent production workloads.

## 12. Use of AI tools

ChatGPT and OpenCode were used to assist with evaluation planning, implementation, dataset generation and verification, result interpretation and report writing. Lehmus-hosted language models were used for automated evaluation and diagnostic investigations.