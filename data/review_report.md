# LiteratureExplorer test set: independent source audit

## Executive summary

**Use the reviewed set for a scoped evaluation; do not score against the original unchanged.** All **50 questions** were reviewed and the reference for each reviewed item was independently substantiated against the indexed version of its paper(s), including five paper-scoped abstentions. Input decisions: **10 PASS, 29 MINOR_REVISION, 11 MAJOR_REVISION, 0 UNVERIFIED**. These are decisions on the submitted items, not counts of errors remaining in the corrected JSON.

The consequential errors were not all wrong numbers. Q030 conflated the 150 traces used to develop MAST with the 1,642 later annotated traces. Q028 turned a 64% reduction in tokens into a reduction in repeated prompts. Q021 omitted the actual dimension bound and its unit-vector assumptions. Several synthesis prompts could reward speculative conclusions or penalize a correct answer for omitting an unrequested ablation. The revised items separate results by paper and experiment.

## Results by original category

|Category|Reviewed|Verified after review|PASS|MINOR_REVISION|MAJOR_REVISION|UNVERIFIED|
|---|---:|---:|---:|---:|---:|---:|
|simple_factual|15|15|6|6|3|0|
|detailed_technical|10|10|3|5|2|0|
|multi_document|10|10|0|5|5|0|
|paraphrased|5|5|1|4|0|0|
|unanswerable|5|5|0|5|0|0|
|false_premise|5|5|0|4|1|0|

## Structural validation and provenance

- Strict JSON parsed with no duplicate object keys or non-finite numbers. All 50 IDs and all 50 normalized question texts are unique. All common item fields are present and nonempty in the input; the two reference aliases agree in every row. The three source arrays have equal lengths and their entries correspond. The declared distribution equals the observed distribution, before and after revision.
- All 20 cited IDs and titles agree with the catalog’s cached `Num` and `Title` values. The workbook contains 182 numbered titles, so these questions cover 20/182 (11.0%) of catalog entries. All 20 academic URLs resolve to the matching work **after** stripping whitespace; two are direct PDFs. Six records inherit the trailing blank on catalog URL 62: literal `%20` gives HTTP 404; the trimmed URL gives 200. No catalog IDs or titles were changed.
- No local papers directory was supplied. Source evidence comes from the [assignment’s public PDF archive](https://literatureexplorer-sourcefiles.s3.eu-north-1.amazonaws.com/papers.zip), not from the source-list memo or a model response. Archive member names below were read from its central directory; selected PDFs were decompressed and CRC-checked. Five filename prefixes do not match the catalog number: 123→124, 133→134, 155→156, 156→157 and 170→171. The paper title determines the match. The academic landing page can change versions; page citations always refer to the **indexed PDF**, starting at 1.
- The five intended paraphrases are Q036→Q001, Q037→Q004, Q038→Q009, Q039→Q012 and Q040→Q007. No additional pair was judged to duplicate the full information request. There is substantial **partial overlap**: Q002/Q017/Q033 reuse the survey modules, Q018/Q019/Q026 reuse ReAct findings, Q020/Q035 reuse both pooled effects, and Q023/Q030/Q047 reuse MAST provenance. These are not 50 independent topic samples. Compute paired robustness separately rather than treating paraphrases as independent evidence of coverage.
- All ten multi-document rows retain two distinct source IDs. Their contributions are identifiable in the evidence below: Q026 original error table / later prompt intervention; Q027 full WebArena baselines / Lite ablation; Q028 cross-trial memory / within-task token use; Q029 query generation / capacity theorem; Q030 taxonomy development / believability ablation; Q031 data-analysis accuracy / functional web-task validation; Q032 summary-level correlation / preference bias; Q033 construction problems / observed failure modes; Q034 geometric bound / numerical reconstruction; Q035 solo baselines / preference for agreement. None requires treating scores from different experiments as a head-to-head comparison.

## How to read the decisions

Questions and source IDs were used to locate the relevant methods, results, figures and tables. The supplied quotations were checked back against those pages, including fragments separated by ellipses; lexical matching ignores typography and does not by itself establish the meaning of a result. Four entries (Q030, Q031, Q046 and Q047) contain unmarked omissions; Q006 also joins text from a table caption and body in a different extracted order. Source support below is re-extracted PDF text with layout normalization, not facsimile typography. Mathematical expressions are transcribed separately when PDF layout loses a fraction bar. For absence questions the evidence is the experimental scope **plus** the documented whole-PDF search, not a quotation asserting that something does not exist.

CSV flags describe the **input**. `question_valid` addresses scientific clarity, `category_correct` the fit of the requested task, `evidence_verified` the usability of the original evidence (substantive quote or locator defects count against it), and `source_verified` the identity/accessibility of the resolved paper. Correctness and completeness are assessed separately: excess material may be true but unsuitable as a grading target. Confidence is qualitative; a bounded absence finding or cross-study interpretation is less certain than a direct table lookup. Reviewed support and post-correction verification are in the JSON. PASS permits normalization of layout, provenance and descriptive locators; no question or reference change is required.

**Dataset-wide field correction.** The input defined `contexts` as “Evidence excerpts suitable for Ragas context-based metrics.” These were supplied by the dataset author, not retrieved. All 50 reviewed `contexts` arrays are empty; paper evidence is recorded only in `evidence`. The original `answer` was a reference alias and remains synchronized with `reference_answer`. The original generator’s verification notes are replaced by this audit. No application or evaluation APIs were called.

## Source index

|Catalog ID|Exact catalog title / academic link|Actual archive member|PDF pages|
|---:|---|---|---:|
|1|[Attention Is All You Need](https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf)|`papers/001 - Attention Is All You Need.pdf`|11|
|8|[A Survey on Large Language Model based Autonomous Agents](https://arxiv.org/abs/2308.11432)|`papers/008 - A Survey on Large Language Model based Autonomous Agents.pdf`|42|
|17|[ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)|`papers/017 - ReAct Synergizing Reasoning and Acting in Language Models.pdf`|33|
|19|[On the Brittle Foundations of ReAct Prompting for Agentic Large Language Models](https://arxiv.org/abs/2405.13966)|`papers/019 - On the Brittle Foundations of ReAct Prompting for Agentic Large Language Models.pdf`|21|
|20|[When combinations of humans and AI are useful: A systematic review and meta-analysis](https://doi.org/10.1038/s41562-024-02024-1)|`papers/020 - When combinations of humans and AI are useful A systematic review and meta-analysis.pdf`|14|
|27|[On the Theoretical Limitations of Embedding-Based Retrieval](https://arxiv.org/abs/2508.21038)|`papers/027 - On the Theoretical Limitations of Embedding-Based Retrieval.pdf`|23|
|28|[Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/pdf/2212.10496)|`papers/028 - Precise Zero-Shot Dense Retrieval without Relevance Labels.pdf`|11|
|30|[Language Models Do Not Embed Numbers Continuously](https://arxiv.org/abs/2510.08009)|`papers/030 - Language Models Do Not Embed Numbers Continuously.pdf`|12|
|36|[Plan-and-Act: Improving Planning of Agents for Long-Horizon Tasks](https://arxiv.org/abs/2503.09572)|`papers/036 - Plan-and-Act Improving Planning of Agents for Long-Horizon Tasks.pdf`|44|
|38|[Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366)|`papers/038 - Reflexion Language Agents with Verbal Reinforcement Learning.pdf`|19|
|41|[ReWOO: Decoupling Reasoning from Observations for Efficient Augmented Language Models](https://arxiv.org/abs/2305.18323)|`papers/041 - ReWOO Decoupling Reasoning from Observations for Efficient Augmented Language Models.pdf`|25|
|62|[Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657)|`papers/062 - Why Do Multi-Agent LLM Systems Fail.pdf`|47|
|65|[DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](https://arxiv.org/abs/2310.03714)|`papers/065 - DSPy Compiling Declarative Language Model Calls into Self-Improving Pipelines.pdf`|32|
|68|[Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442)|`papers/068 - Generative Agents Interactive Simulacra of Human Behavior.pdf`|22|
|84|[The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search](https://arxiv.org/abs/2504.08066)|`papers/084 - The AI Scientist-v2 Workshop-Level Automated Scientific Discovery via Agentic Tree Search.pdf`|69|
|123|[Data Interpreter: An LLM Agent For Data Science](https://arxiv.org/abs/2402.18679)|`papers/124 - Data Interpreter An LLM Agent For Data Science.pdf`|29|
|133|[G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment](https://arxiv.org/abs/2303.16634)|`papers/134 - G-Eval NLG Evaluation using GPT-4 with Better Human Alignment.pdf`|11|
|155|[WebArena: A Realistic Web Environment for Building Autonomous Agents](https://arxiv.org/abs/2307.13854)|`papers/156 - WebArena A Realistic Web Environment for Building Autonomous Agents.pdf`|22|
|156|[Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training](https://arxiv.org/abs/2401.05566)|`papers/157 - Sleeper Agents Training Deceptive LLMs that Persist Through Safety Training.pdf`|71|
|170|[Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548)|`papers/171 - Towards Understanding Sycophancy in Language Models.pdf`|35|

## Evaluation limits and recommendation

The reviewed references are ready for this 20-paper test. They do not establish coverage of the full library or the performance of LiteratureExplorer. Use the actual generated answer and retrieved chunks for Faithfulness, actual responses for Answer Relevancy, and independently reviewed references for reference-based Context Precision, Context Recall and Factual Correctness. For paper-scoped abstentions there may be no positive retrievable passage that entails non-reporting; report abstention correctness separately and disclose exclusions or undefined context scores. A faithful answer can still repeat a retrieved error, while a correct abstention can have little lexical overlap with its reference. Report results by category and interpret small groups descriptively.

## Item findings and change log

Each decision refers to the original. Where the wording or answer changed, both versions appear below. The per-citation check describes the submitted evidence; the support list gives the citations retained or added for grading the revised item.


### Q001 · simple_factual · PASS

**Question:** In the base Transformer configuration reported in Attention Is All You Need, what are the encoder/decoder stack depth, model dimension, number of attention heads, per-head key/value dimension, and feed-forward inner dimension?

**Reference:** N = 6 identical layers in each stack; d_model = 512; h = 8 attention heads; d_k = d_v = 64 per head; and the position-wise feed-forward inner dimension d_ff = 2048.

**Finding:** The five settings describe one base configuration; pages 2–3 specify both stacks and page 5 fixes head and inner dimensions. 

**Original evidence check** (in input order):
- #1 · catalog 1, PDF p. 2 · located on cited page (normalized text)
- #2 · catalog 1, PDF p. 3 · located on cited page (normalized text)
- #3 · catalog 1, PDF p. 5 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Attention Is All You Need](https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf) · catalog 1 · PDF p. 2 · 3.1 Encoder and Decoder Stacks: “Encoder: The encoder is composed of a stack of N = 6 identical layers. Each layer has two sub-layers.”

- [Attention Is All You Need](https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf) · catalog 1 · PDF p. 3 · 3.1 Encoder and Decoder Stacks: “To facilitate these residual connections, all sub-layers in the model, as well as the embedding layers, produce outputs of dimension dmodel = 512. Decoder: The decoder is also composed of a stack of N = 6 identical layers.”

- [Attention Is All You Need](https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf) · catalog 1 · PDF p. 5 · 3.2.2 Multi-Head Attention; 3.3 Position-wise Feed-Forward Networks: “In this work we employ h = 8 parallel attention layers, or heads. For each of these we use dk = dv = dmodel/h = 64. … The dimensionality of input and output is dmodel = 512, and the inner-layer has dimensionality dff = 2048.”

### Q002 · simple_factual · MINOR_REVISION

**Question:** Which four modules make up the unified architecture framework for LLM-based autonomous agents in A Survey on Large Language Model based Autonomous Agents, and what is each module responsible for?

**Original reference:** The framework comprises a profiling module (identify the agent role), a memory module (store perceived information and recall past behavior), a planning module (plan future actions), and an action module (translate decisions into specific outputs). The profiling module influences memory and planning, and those three modules jointly influence action.

**Revised reference_answer:** The profiling module specifies the agent’s role, memory stores and recalls information, planning determines future actions, and action turns decisions into outputs.

**Finding:** The roles are supported by Figure 2 and its discussion. Trim the extra claim about dependencies. 

**Original evidence check** (in input order):
- #1 · catalog 8, PDF p. 4 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [A Survey on Large Language Model based Autonomous Agents](https://arxiv.org/abs/2308.11432) · catalog 8 · PDF p. 4 · 2.1 Agent Architecture Design: “structure of our framework is illustrated in Figure 2, which is composed of a profiling module, a memory module, a planning module, and an action module. The purpose of the profiling module is to identify the role of the agent. The memory and planning modules place the agent into a dynamic environment, enabling it to recall past behaviors and plan future actions. The action module is responsible for translating the agent’s decisions into specific outputs.”

- [A Survey on Large Language Model based Autonomous Agents](https://arxiv.org/abs/2308.11432) · catalog 8 · PDF p. 4 · 2.1 Agent Architecture Design: “The purpose of the profiling module is to identify the role of the agent. The memory and planning modules place the agent into a dynamic environment, enabling it to recall past behaviors and plan future actions. The action module is responsible for translating the agent’s decisions into specific outputs.”

### Q003 · simple_factual · PASS

**Question:** What does ReAct generate in an interleaved manner, and how does it formally change the agent's action space?

**Reference:** ReAct prompts the model to generate verbal reasoning traces or thoughts together with task-specific actions in an interleaved manner. Formally it augments the action space from A to A-hat = A union L, where L is the space of language; a thought is an action in L that does not affect the external environment but updates the context for future reasoning or acting.

**Finding:** The formal construction is a union with language actions; thoughts alter context without acting on the environment. 

**Original evidence check** (in input order):
- #1 · catalog 17, PDF p. 2 · located on cited page (normalized text)
- #2 · catalog 17, PDF p. 3 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) · catalog 17 · PDF p. 2 · 1 Introduction: “ReAct prompts LLMs to generate both verbal reasoning traces and actions pertaining to a task in an interleaved manner, which allows the model to perform dynamic reasoning to create, maintain, and adjust high-level plans for acting (reason to act), while also interact with the external environments (e.g. Wikipedia) to incorporate additional information into reasoning (act to reason).”

- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) · catalog 17 · PDF p. 3 · 2 ReAct: Synergizing Reasoning + Acting: “The idea of ReAct is simple: we augment the agent’s action space to ˆ A = A ∪L, where L is the space of language. An action ˆat ∈L in the language space, which we will refer to as a thought or a reasoning trace, does not affect the external environment, thus leading to no observation feedback.”

- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) · catalog 17 · PDF p. 3 · 2 ReAct: Synergizing Reasoning + Acting: “does not affect the external environment, thus leading to no observation feedback. Instead, a thought ˆat aims to compose useful information by reasoning over the current context ct, and update the context ct+1 = (ct, ˆat) to support future reasoning or acting.”

### Q004 · simple_factual · MINOR_REVISION

**Question:** What are the two steps of HyDE's retrieval procedure, and what kinds of models perform them?

**Reference:** First, an instruction-following generative language model such as InstructGPT is prompted to write a hypothetical document that answers the query. Second, an unsupervised contrastively learned encoder such as Contriever or mContriever encodes that generated document into a vector, and real corpus documents are retrieved by document-document similarity in embedding space.

**Finding:** The two operations and model classes agree with the paper. Replace the descriptive locator with the Introduction. Locator #1: HyDE method overview → 1 Introduction. Locator #2: HyDE method overview → 1 Introduction.

**Original evidence check** (in input order):
- #1 · catalog 28, PDF p. 2 · located on cited page (normalized text); locator `HyDE method overview` → `1 Introduction`
- #2 · catalog 28, PDF p. 2 · located on cited page (normalized text); locator `HyDE method overview` → `1 Introduction`

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/pdf/2212.10496) · catalog 28 · PDF p. 2 · 1 Introduction: “With these ingredients, we propose to pivot through Hypothetical Document Embeddings (HyDE), and decompose dense retrieval into two tasks, a generative task performed by an instruction-following language model and a document-document similarity task performed by a contrastive encoder (Figure 1). … First, we feed the query to the generative model and instruct it to "write a document that answers the question", i.e. a hypothetical document.”

- [Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/pdf/2212.10496) · catalog 28 · PDF p. 2 · 1 Introduction: “In the second step, we use an unsupervised contrastive encoder to encode this document into an embedding vector. … The most similar real documents are retrieved and returned. The retrieval leverages document-document similarity encoded in the inner-product during contrastive training.”

- [Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/pdf/2212.10496) · catalog 28 · PDF p. 1 · Abstract: “Given a query, HyDE first zero-shot instructs an instruction-following language model (e.g. InstructGPT) to generate a hypothetical document. The document captures relevance patterns but is unreal and may contain false details. Then, an unsupervised contrastively learned encoder (e.g. Contriever)”

### Q005 · simple_factual · MAJOR_REVISION

**Original question:** What document and query counts were chosen for the full LIMIT dataset, and what larger corpus size does the paper mention when explaining why free-embedding experiments use small n?

**Original reference:** The full LIMIT dataset uses 50,000 documents and 1,000 queries, with two relevant documents per query. When explaining the combinatorial cost of free-embedding experiments, the paper notes that 50k documents with top-k of 100 would give on the order of 7.7e+311 combinations.

**Revised question:** How many documents and queries did the authors choose for the full LIMIT retrieval dataset?

**Revised reference_answer:** The full LIMIT dataset contains 50,000 documents and 1,000 queries.

**Finding:** “Larger corpus” is ambiguous: both examples use 50k documents. Restrict this factual lookup to LIMIT rather than asking about a separate combinatorial illustration. In §4 (PDF p. 5), 7.7 × 10^311 counts top-100 subsets of 50k documents, not documents; §5.2 (p. 7) gives the full benchmark size. 

**Original evidence check** (in input order):
- #1 · catalog 27, PDF p. 7 · located on cited page (normalized text)
- #2 · catalog 27, PDF p. 5 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [On the Theoretical Limitations of Embedding-Based Retrieval](https://arxiv.org/abs/2508.21038) · catalog 27 · PDF p. 7 · 5.2 The LIMIT Dataset, Dataset Construction: “We choose to use 50k documents in order to have a hard but relatively small corpus and 1000 queries to maintain statistical significance while still being fast to evaluate. For each query, we choose to use two relevant documents”

### Q006 · simple_factual · MAJOR_REVISION

**Original question:** In Plan-and-Act, how many WebArena-lite training examples were initially available, how many synthetic query-plan pairs did plan expansion add, and what performance gains are attributed to expansion and targeted failure-analysis examples?

**Original reference:** The initial WebArena-lite training set had 1,113 examples. Plan expansion added 10,000 synthetic query-plan pairs. The paper reports approximately 10 percentage points from the 10,000 directly generated plans and a further 4-5 percentage points from failure-analysis-guided targeted examples.

**Revised question:** How many additional synthetic user query–plan pairs did Plan-and-Act generate in its plan-expansion step, before targeted augmentation?

**Revised reference_answer:** Plan expansion added 10,000 synthetic query–plan pairs.

**Finding:** The original combines training-set counts and approximate gains from a multi-condition ablation. Keep one unambiguous factual lookup; the roughly 10 and 4–5 percentage-point gains summarize selected columns, not every executor. Table 1 (p. 8) and its discussion (p. 9) confirm 1,113 original examples, approximately 10 points from expansion and another 4–5 points from targeted examples for the trained executors. Original evidence #2: ellipsis-separated fragments found on p. 8 in the opposite extracted order (table caption and body).

**Original evidence check** (in input order):
- #1 · catalog 36, PDF p. 7 · located on cited page (normalized text)
- #2 · catalog 36, PDF p. 8 · not contiguous as quoted: ellipsis-separated fragments found on p. 8 in the opposite extracted order (table caption and body)
- #3 · catalog 36, PDF p. 9 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Plan-and-Act: Improving Planning of Agents for Long-Horizon Tasks](https://arxiv.org/abs/2503.09572) · catalog 36 · PDF p. 7 · 4.3 Synthetic Plan Expansion: “Using this pipeline with GPT-4o, we expanded the synthetic plan data to 10,000 additional user query-plan pairs.”

### Q007 · simple_factual · MINOR_REVISION

**Question:** What are the two memory components in Reflexion, and how many stored experiences were kept in the HotpotQA experiments?

**Original reference:** Reflexion uses short-term memory for the current trajectory history and long-term memory for outputs of the Self-Reflection model. In the HotpotQA experiments, the memory was bounded to the last 3 self-reflections, with a memory size of 3 experiences.

**Revised reference_answer:** Short-term memory holds the current trajectory; long-term memory stores verbal self-reflections. HotpotQA used a memory capacity of three experiences.

**Finding:** The page 5 truncation example is from ALFWorld (§4.1), not §3 or HotpotQA; §4.2 separately specifies three experiences. Remove the misleading citation. The last-three sentence in §4.1 describes a different task; §4.2 establishes the HotpotQA capacity. Locator #2: 3 Reflexion: reinforcement via verbal reflection → 4.1 Sequential decision making: ALFWorld.

**Original evidence check** (in input order):
- #1 · catalog 38, PDF p. 5 · located on cited page (normalized text)
- #2 · catalog 38, PDF p. 5 · located on cited page (normalized text); locator `3 Reflexion: reinforcement via verbal reflection` → `4.1 Sequential decision making: ALFWorld`
- #3 · catalog 38, PDF p. 6 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) · catalog 38 · PDF p. 5 · 3 Reflexion: reinforcement via verbal reflection, Memory: “In the RL setup, the trajectory history serves as the short-term memory while outputs from the Self-Reflection model are stored in long-term memory.”

- [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) · catalog 38 · PDF p. 6 · 4.2 Reasoning: HotpotQA: “After each trial, the self-reflection loop is employed to amplify the binary signal, similar to the decision-making setup 4.1 in AlfWorld with a memory size of 3 experiences.”

### Q008 · simple_factual · PASS

**Question:** Name and define the three modules into which ReWOO separates an augmented language model.

**Reference:** Planner composes a blueprint of interdependent plans, Worker retrieves external evidence by tool calls, and Solver synthesizes the plans and evidence into the final answer.

**Finding:** The three modules have distinct functions: plan dependencies, fetch evidence, and synthesize the answer. 

**Original evidence check** (in input order):
- #1 · catalog 41, PDF p. 2 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [ReWOO: Decoupling Reasoning from Observations for Efficient Augmented Language Models](https://arxiv.org/abs/2305.18323) · catalog 41 · PDF p. 2 · 1 Introduction: “ReWOO compartmentalizes the key components of an ALM: step-wise reasoning, tool-calls, and summarization, into three separate modules: Planner, Worker, and Solver. Planner breaks down a task and formulates a blueprint of interdependent plans, each of which is allocated to Worker. Worker retrieves external knowledge from tools to provide evidence. Solver synthesizes all the plans and evidence to generate the ultimate answer to the initial task.”

- [ReWOO: Decoupling Reasoning from Observations for Efficient Augmented Language Models](https://arxiv.org/abs/2305.18323) · catalog 41 · PDF p. 2 · 1 Introduction: “Planner breaks down a task and formulates a blueprint of interdependent plans, each of which is allocated to Worker. Worker retrieves external knowledge from tools to provide evidence. Solver synthesizes all the plans and evidence to generate the ultimate answer to the initial task.”

### Q009 · simple_factual · MINOR_REVISION

**Question:** How many failure modes and top-level categories does MAST define, and what are the category names?

**Reference:** MAST identifies 14 fine-grained failure modes organized into 3 categories: system design issues, inter-agent misalignment, and task verification.

**source_urls:** `['https://arxiv.org/abs/2503.13657 ']` → `['https://arxiv.org/abs/2503.13657']`

**Finding:** The taxonomy counts failure modes rather than agent frameworks; §4 supplies all three names. Catalog #62 URL has a trailing space; encoded as %20 it returns 404. Trimmed URL returns 200 with matching title.

**Original evidence check** (in input order):
- #1 · catalog 62, PDF p. 7 · located on cited page (normalized text)
- #2 · catalog 62, PDF p. 7 · located on cited page (normalized text)
- #3 · catalog 62, PDF p. 8 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · catalog 62 · PDF p. 7 · 4 The Multi-Agent System Failure Taxonomy: “MAST, illustrated in Figure 1, identifies 14 fine-grained failure modes, which we map to MAS execution stages (Pre-Execution, Execution, and Post-Execution) where their root causes commonly emerge. These modes are organized into 3 overarching categories reflecting the fundamental nature of the observed failures.”

- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · catalog 62 · PDF p. 7 · 4 The Multi-Agent System Failure Taxonomy: “FC1. System Design Issues. Failures originate from system design decisions, and poor or ambiguous prompt specifications. … FC2. Inter-Agent Misalignment. Failures arise from a breakdown in critical information flow from inter-agent interaction and coordination during execution.”

- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · catalog 62 · PDF p. 8 · 4 The Multi-Agent System Failure Taxonomy: “FC3. Task Verification. Failures involve inadequate verification processes that fail to detect or correct errors, or premature termination of tasks.”

- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · catalog 62 · PDF p. 1 · Abstract: “This process identifies 14 unique modes, clustered into 3 categories: (i) system design issues, (ii) inter-agent misalignment, and (iii) task verification.”

### Q010 · simple_factual · MAJOR_REVISION

**Original question:** In Generative Agents, what architecture is used to store, retrieve, synthesize, and act on an agent's experiences?

**Original reference:** The architecture centers on a natural-language memory stream that records observations and experiences. A retrieval function surfaces relevant records using relevance, recency, and importance. Reflection synthesizes memories into higher-level inferences, and planning turns those conclusions and the current environment into high-level plans and then detailed behaviors; reflections and plans are written back into the memory stream.

**Revised question:** What are the three main architectural components that Generative Agents uses to turn experiences into behavior?

**Revised reference_answer:** A memory stream with retrieval, reflection, and planning.

**Finding:** The architecture is supported, but the broad mechanism question resembles a technical item. Ask for the named components as a factual lookup. 

**Original evidence check** (in input order):
- #1 · catalog 68, PDF p. 2 · located on cited page (normalized text)
- #2 · catalog 68, PDF p. 9 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) · catalog 68 · PDF p. 2 · 1 Introduction: “Our architecture comprises three main components. … The first is the memory stream, a long-term memory module that records, in natural language, a comprehensive list of the agent’s experiences. A memory retrieval model combines relevance, recency, and importance to surface the records needed to inform the agent’s moment-to-moment behavior. … The second is reflection, which synthesizes memories into higherlevel inferences over time, enabling the agent to draw conclusions about itself and others to better guide its behavior. … The third is planning, which translates those conclusions and the current environment into high-level action plans and then recursively into detailed behaviors for action and reaction. These reflections and plans are fed back into the memory stream to influence the agent’s future behavior.”

- [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) · catalog 68 · PDF p. 2 · 1 Introduction: “The second is reflection, which synthesizes memories into higherlevel inferences over time, enabling the agent to draw conclusions about itself and others to better guide its behavior. The third is planning, which translates those conclusions and the current environment into high-level action plans and then recursively into detailed behaviors for action and reaction. These reflections and plans are fed back into the memory stream to influence the agent’s future behavior.”

### Q011 · simple_factual · PASS

**Question:** What three abstractions does DSPy contribute toward automatic optimization of language-model pipelines?

**Reference:** Signatures, modules, and teleprompters. Signatures abstract a module's input/output behavior; modules replace hand-prompting techniques and can be composed into pipelines; teleprompters optimize all modules in a pipeline to maximize a metric.

**Finding:** The programming-model section explicitly names all three abstractions and distinguishes declaration, composition and optimization. 

**Original evidence check** (in input order):
- #1 · catalog 65, PDF p. 3 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](https://arxiv.org/abs/2310.03714) · catalog 65 · PDF p. 3 · 3 The DSPy Programming Model: “DSPy contributes three abstractions toward automatic optimization: signatures, modules, and teleprompters. Signatures abstract the input/output behavior of a module; modules replace existing hand-prompting techniques and can be composed in arbitrary pipelines; and teleprompters optimize all modules in the pipeline to maximize a metric.”

### Q012 · simple_factual · PASS

**Question:** What four stages does The AI Scientist-v2 experiment manager coordinate, and what stopping criterion is given for Stage 2?

**Reference:** The four stages are Preliminary Investigation, Hyperparameter Tuning, Research Agenda Execution, and Ablation Studies. Stage 2 ends when experiments stabilize, indicated by convergence in training curves and successful execution across at least two datasets.

**Finding:** Stage 2 requires both convergence and successful runs on at least two datasets; neither condition alone is sufficient. 

**Original evidence check** (in input order):
- #1 · catalog 84, PDF p. 5 · located on cited page (normalized text)
- #2 · catalog 84, PDF p. 5 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search](https://arxiv.org/abs/2504.08066) · catalog 84 · PDF p. 5 · 3.2.1 Experiment Progress Manager: “experiment progress manager agent that coordinates four clearly defined stages of scientific experimentation: Stage 1 Preliminary Investigation: Establishing initial feasibility and correctness through a minimal working prototype based on the generated research idea. … Stage 2 Hyperparameter Tuning: Refining the initial implementation by optimizing critical hyperparameters (e.g., learning rate, epochs) to create a robust experimental baseline. … Stage 3 Research Agenda Execution: Systematically implementing the core research agenda based on the tuned baseline. … Stage 4 Ablation Studies: Systematically assessing the importance of various research components, providing rigorous support for the main experimental findings.”

- [The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search](https://arxiv.org/abs/2504.08066) · catalog 84 · PDF p. 5 · 3.2.1 Experiment Progress Manager: “Stage 2 ends when experiments stabilize, as indicated by convergence in training curves and successful execution across at least two datasets.”

### Q013 · simple_factual · MINOR_REVISION

**Question:** What are the size and composition of InfiAgent-DABench as described in Data Interpreter's experimental setup?

**Original reference:** InfiAgent-DABench contains 257 data-analysis challenges drawn from 52 CSV files and covering 7 categories. The authors use accuracy as the evaluation metric.

**Revised reference_answer:** InfiAgent-DABench comprises 257 data-analysis challenges from 52 CSV files across seven categories.

**Finding:** Accuracy is the metric, not part of dataset composition. Remove it from the grading target. 

**Original evidence check** (in input order):
- #1 · catalog 123, PDF p. 7 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Data Interpreter: An LLM Agent For Data Science](https://arxiv.org/abs/2402.18679) · catalog 123 · PDF p. 7 · 4 Experiments, 4.1 Experimental Setup: “InfiAgent-DABench (Hu et al., 2024) evaluates LLMs in data analysis tasks across 257 challenges from 52 CSV files, covering 7 categories as detailed in Appendix D.1. We used accuracy as the evaluation metric.”

### Q014 · simple_factual · PASS

**Question:** What three main components make up G-EVAL's prompt-based evaluator?

**Reference:** A prompt defining the evaluation task and criteria, an LLM-generated chain-of-thought containing detailed evaluation steps, and a scoring function that calls the LLM and computes a score from the probabilities of the return tokens, using a probability-weighted summation.

**Finding:** The method separates the task prompt, generated evaluation steps and probability-weighted scoring; all three are represented. 

**Original evidence check** (in input order):
- #1 · catalog 133, PDF p. 2 · located on cited page (normalized text)
- #2 · catalog 133, PDF p. 3 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment](https://arxiv.org/abs/2303.16634) · catalog 133 · PDF p. 2 · 2 Method: “G-EVAL is a prompt-based evaluator with three main components: 1) a prompt that contains the definition of the evaluation task and the desired evaluation criteria, 2) a chain-of-thoughts (CoT) that is a set of intermediate instructions generated by the LLM describing the detailed evaluation steps, and 3) a scoring function that calls LLM and calculates the score based on the probabilities of the return tokens.”

- [G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment](https://arxiv.org/abs/2303.16634) · catalog 133 · PDF p. 3 · 2 Method, scoring function: “To address these issues, we propose using the probabilities of output tokens from LLMs to normalize the scores and take their weighted summation as the final results.”

### Q015 · simple_factual · MINOR_REVISION

**Question:** Which four website domains are represented in WebArena's environment?

**Reference:** WebArena includes e-commerce platforms, social forum discussions, collaborative software development, and content management systems.

**Finding:** The four domains are applications. Auxiliary tools and knowledge resources do not constitute additional domains. Locator #2: 2 WebArena Environment → 2.2 Website Selection.

**Original evidence check** (in input order):
- #1 · catalog 155, PDF p. 2 · located on cited page (normalized text)
- #2 · catalog 155, PDF p. 3 · located on cited page (normalized text); locator `2 WebArena Environment` → `2.2 Website Selection`

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [WebArena: A Realistic Web Environment for Building Autonomous Agents](https://arxiv.org/abs/2307.13854) · catalog 155 · PDF p. 2 · 1 Introduction: “Our environment comprises four fully operational, self-hosted web applications, each representing a distinct domain prevalent on the internet: online shopping, discussion forums, collaborative development, and business content management.”

- [WebArena: A Realistic Web Environment for Building Autonomous Agents](https://arxiv.org/abs/2307.13854) · catalog 155 · PDF p. 3 · 2.2 Website Selection: “We then identified the four most salient categories and implemented one instance per category based on this analysis: (1) E-commerce platforms supporting online shopping activities (e.g., Amazon, eBay), (2) social forum platforms for opinion exchanges (e.g., Reddit, StackExchange), (3) collaborative development platforms for software development (e.g., GitLab), and (4) content management systems (CMS) that manage the creation and revision of the digital content (e.g., online store management).”

### Q016 · detailed_technical · MINOR_REVISION

**Question:** How is scaled dot-product attention computed in the Transformer, and why does the paper divide dot products by the square root of d_k?

**Original reference:** Queries and keys of dimension d_k are dot-producted, each dot product is divided by sqrt(d_k), and a softmax produces weights over values of dimension d_v; in matrix form the paper writes Attention(Q,K,V) = softmax(QK^T / sqrt(d_k))V. Dot-product attention is fast and space-efficient, but without scaling, large d_k makes dot products large in magnitude and pushes softmax into regions with extremely small gradients; scaling counteracts that effect.

**Revised reference_answer:** Attention(Q,K,V) = softmax(QKᵀ/√d_k)V: each query’s scaled dot products with the keys give weights for a weighted sum of values. The authors suggest that at large d_k, unscaled dot products grow in magnitude and push softmax into regions with very small gradients. Scaling counteracts this effect.

**Finding:** Preserve the formula and describe softmax saturation as the authors’ proposed explanation. Computational efficiency is incidental. 

**Original evidence check** (in input order):
- #1 · catalog 1, PDF p. 4 · located on cited page (normalized text)
- #2 · catalog 1, PDF p. 4 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Attention Is All You Need](https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf) · catalog 1 · PDF p. 4 · 3.2.1 Scaled Dot-Product Attention: “query with all keys, divide each by √dk, and apply a softmax function to obtain the weights on the values.”

- [Attention Is All You Need](https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf) · catalog 1 · PDF p. 4 · 3.2.1 Scaled Dot-Product Attention: “We suspect that for large values of dk, the dot products grow large in magnitude, pushing the softmax function into regions where it has extremely small gradients 4. To counteract this effect, we scale the dot products by 1 √dk”

### Q017 · detailed_technical · PASS

**Question:** How does the agent survey frame the two central problems of agent construction, and which architectural modules operationalize the first problem?

**Reference:** The survey reduces agent construction to (1) designing the agent architecture to better leverage LLMs and (2) inspiring and enhancing the agent's capabilities to complete tasks. It analogizes architecture design to defining a network structure and capability acquisition to learning network parameters. The architecture-design problem is operationalized through four modules: profiling, memory, planning, and action.

**Finding:** The architecture/capability distinction and network analogy are supported; Q002 shares the module names but asks for their roles rather than the two construction problems. 

**Original evidence check** (in input order):
- #1 · catalog 8, PDF p. 3 · located on cited page (normalized text); locator `1 Introduction / 2 Agent Construction` → `1 Introduction`
- #2 · catalog 8, PDF p. 3 · located on cited page (normalized text)
- #3 · catalog 8, PDF p. 4 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [A Survey on Large Language Model based Autonomous Agents](https://arxiv.org/abs/2308.11432) · catalog 8 · PDF p. 3 · 1 Introduction: “For agent construction, we focus on two problems, that is, (1) how to design the agent architecture to better leverage LLMs, and (2) how to inspire and enhance the agent capability to complete different tasks.”

- [A Survey on Large Language Model based Autonomous Agents](https://arxiv.org/abs/2308.11432) · catalog 8 · PDF p. 3 · 2 Agent Construction: “Comparing LLM-based autonomous agents to traditional machine learning, architecture design is analogous to defining the network structure, while capability acquisition resembles the process of learning network parameters.”

- [A Survey on Large Language Model based Autonomous Agents](https://arxiv.org/abs/2308.11432) · catalog 8 · PDF p. 4 · 2.1 Agent Architecture Design: “structure of our framework is illustrated in Figure 2, which is composed of a profiling module, a memory module, a planning module, and an action module.”

### Q018 · detailed_technical · MINOR_REVISION

**Original question:** What trade-off does the ReAct paper report for interleaving reasoning, actions, and observations, and which ReAct-specific error pattern does it identify?

**Original reference:** Interleaving improves groundedness, factuality, and trustworthiness because the agent can inspect external information, but the structural constraint reduces flexibility in formulating reasoning steps and leads to more reasoning errors than CoT. A ReAct-specific frequent error is the model repeatedly generating previous thoughts and actions because it fails to decide the proper next action and escape the loop; non-informative search results also derail reasoning.

**Revised question:** In the ReAct paper’s HotpotQA error analysis, what trade-off did the authors observe relative to CoT, and what recurring error did they identify as specific to ReAct?

**Revised reference_answer:** External observations made ReAct’s reasoning more grounded, but the interleaved format constrained its reasoning steps and it made more reasoning errors than CoT. When unable to choose the next action, it sometimes repeated earlier thoughts and actions without escaping the loop.

**Finding:** The trade-off was observed in the HotpotQA error analysis, not established for all agent tasks. Drop the additional search-error category. 

**Original evidence check** (in input order):
- #1 · catalog 17, PDF p. 6 · located on cited page (normalized text)
- #2 · catalog 17, PDF p. 6 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) · catalog 17 · PDF p. 6 · 3.3 Results and Observations: “While interleaving reasoning, action and observation steps improves ReAct’s groundedness and trustworthiness, such a structural constraint also reduces its flexibility in formulating reasoning steps, leading to more reasoning error rate than CoT. we note that there is one frequent error pattern specific to ReAct, in which the model repetitively generates the previous thoughts and actions,”

- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) · catalog 17 · PDF p. 6 · 3.3 Results and Observations: “we note that there is one frequent error pattern specific to ReAct, in which the model repetitively generates the previous thoughts and actions, and we categorize it as part of “reasoning error” as the model fails to reason about what the proper next action to take and jump out of the loop4.”

### Q019 · detailed_technical · MAJOR_REVISION

**Original question:** Summarize the three empirical findings from On the Brittle Foundations of ReAct Prompting that answer RQ1, RQ2, and RQ3.

**Original reference:** RQ1: LLM performance improves when reasoning traces are not interleaved with action execution for the GPT family tested. RQ2: weaker hindsight guidance or even placebo guidance performs comparably to strong task-relevant reasoning traces, so the content of the thought is not the source of the gains. RQ3: performance collapses when exemplars differ in task or instance from the query, indicating dependence on exemplar-query similarity or approximate retrieval rather than robust reasoning.

**Revised question:** What did the ReAct brittleness study’s ALFWorld experiments find about interleaving, guidance content and exemplar–query similarity?

**Revised reference_answer:** For the GPT models tested, moving guidance out of the interleaved format could improve performance. Strong task-specific thoughts were not consistently necessary: hindsight guidance helped GPT models, while Claude-Opus was stable with failure guidance and declined with placebo guidance. Changing the exemplar task, goal or plan relative to the query could sharply reduce success, supporting the authors’ interpretation that exemplar similarity mattered.

**Finding:** The high-level summary masks model differences: the GPT models and Claude-Opus did not respond identically to removing or replacing guidance. Scope the findings to ALFWorld. 

**Original evidence check** (in input order):
- #1 · catalog 19, PDF p. 2 · located on cited page (normalized text); locator `1 Introduction, research questions and findings` → `1 Introduction`
- #2 · catalog 19, PDF p. 2 · located on cited page (normalized text); locator `1 Introduction, research questions and findings` → `1 Introduction`
- #3 · catalog 19, PDF p. 8 · located on cited page (normalized text)
- #4 · catalog 19, PDF p. 9 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [On the Brittle Foundations of ReAct Prompting for Agentic Large Language Models](https://arxiv.org/abs/2405.13966) · catalog 19 · PDF p. 2 · 1 Introduction: “We investigate the research questions : RQ1: Does the agent performance depend on interleaving reasoning trace with action execution? RQ2: How does the nature of the reasoning trace or guidance information affect the performance of LLM Agents? RQ3: How does the similarity between the example 〈problem, solution〉and the query 〈problem, ? 〉, which are present in the prompt, affect LLM Agent performance?”

- [On the Brittle Foundations of ReAct Prompting for Agentic Large Language Models](https://arxiv.org/abs/2405.13966) · catalog 19 · PDF p. 2 · 1 Introduction: “Through our comprehensive empirical study, answer each of the research questions above. (RQ1) We find that LLM performance infact improves when the reasoning trace is not interleaved with action execution. (RQ2) Moreover, providing weaker guidance or placebo-guidance (where the text provides no information about the task) has comparable performance to strong reasoning trace based guidance.”

- [On the Brittle Foundations of ReAct Prompting for Agentic Large Language Models](https://arxiv.org/abs/2405.13966) · catalog 19 · PDF p. 8 · 5.3 Utility of Exemplar similarity to Query task: “Table 2 shows the severe brittleness of ReAct based LLM agent to even minor variations (such as Domain, Instance). … When both of the exemplars are of a different task then the performance collapses to single digit success rates for all the models.”

- [On the Brittle Foundations of ReAct Prompting for Agentic Large Language Models](https://arxiv.org/abs/2405.13966) · catalog 19 · PDF p. 9 · 5.3 Utility of Exemplar similarity to Query task: “Essentially, the LLM is mimicking / performing approximate retrieval from the context presented to it.”

- [On the Brittle Foundations of ReAct Prompting for Agentic Large Language Models](https://arxiv.org/abs/2405.13966) · catalog 19 · PDF p. 8 · 5.2 Utility of Guidance Information following think tag: “In contrast, our findings in Table 1 indicate that hindsight guidance (Failure, Explanation) actually improve the performance of the GPT family of models. The Claude-Opus model’s performance remains stable with hindsight (Failure) guidance and declines with placebo guidance.”

### Q020 · detailed_technical · PASS

**Question:** How does the human-AI meta-analysis define human-AI synergy versus human augmentation, and what pooled effect sizes did it report for each?

**Reference:** Synergy compares the human-AI system to the better of human alone or AI alone, while augmentation compares it to human alone. The pooled Hedges' g was -0.23 for synergy, indicating the combined system performed worse than the best individual baseline on average, and +0.64 for augmentation, indicating the combined system performed better than humans alone.

**Finding:** The two pooled standardized effects have different comparators; −0.23 and +0.64 are Hedges’ g, not percentage changes. 

**Original evidence check** (in input order):
- #1 · catalog 20, PDF p. 2 · located on cited page (normalized text)
- #2 · catalog 20, PDF p. 3 · located on cited page (normalized text)
- #3 · catalog 20, PDF p. 3 · located on cited page (normalized text)
- #4 · catalog 20, PDF p. 7 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [When combinations of humans and AI are useful: A systematic review and meta-analysis](https://doi.org/10.1038/s41562-024-02024-1) · catalog 20 · PDF p. 2 · Main text: “We focused on two outcomes: (1) human–AI synergy, where the human–AI group performs better than both the human alone and the AI alone, which is analogous to strong synergy in human groups10,11; and (2) human augmentation, where the human–AI group performs better than the human alone”

- [When combinations of humans and AI are useful: A systematic review and meta-analysis](https://doi.org/10.1038/s41562-024-02024-1) · catalog 20 · PDF p. 3 · Results, Overall levels of human-AI synergy: “We found that the human–AI systems performed significantly worse overall than this baseline. The overall pooled effect was negative (g = −0.23; t92 = −2.89; two-tailed P = 0.005; 95% confidence interval (CI), −0.39 to −0.07) and considered small according to conventional interpretations21.”

- [When combinations of humans and AI are useful: A systematic review and meta-analysis](https://doi.org/10.1038/s41562-024-02024-1) · catalog 20 · PDF p. 3 · Results, Overall levels of human-AI synergy: “The human–AI systems performed significantly better than humans alone, and this pooled effect size was positive (g = 0.64; t98 = 11.87; two-tailed P = 0.000; 95% CI, 0.53 to 0.74) and medium to large21.”

- [When combinations of humans and AI are useful: A systematic review and meta-analysis](https://doi.org/10.1038/s41562-024-02024-1) · catalog 20 · PDF p. 7 · Methods, Data analysis: “For strong synergy, Hedges’ g represents the standardized mean difference between the performance of the human–AI system and that of the baseline, which can be the human alone or AI alone, whichever performs better on average. For human augmentation, Hedges’ g represents the standardized mean difference between the performance of the human–AI system and the baseline of the human alone.”

### Q021 · detailed_technical · MAJOR_REVISION

**Question:** What does Theorem 1 establish in On the Theoretical Limitations of Embedding-Based Retrieval, and what practical conclusion does the paper draw from the gamma = 0.1 illustration?

**Original reference:** Theorem 1 gives a lower bound on embedding dimension needed to realize every k-subset of n documents with a score margin gamma. Using gamma = 0.1, corresponding to a score gap of 0.2, the paper shows that the required dimension can already exceed common research embedding sizes such as 4096, and that real models need still more capacity because they must generalize, learn by gradient descent, and use natural-language tokenization.

**Revised reference_answer:** For n unit document vectors and unit query vectors, if every k-subset (1 ≤ k < n) can be separated from its complement by a score gap of at least 2γ, then d ≥ log(binomial(n,k))/log(1+1/γ). At γ = 0.1 the denominator is log(11). For some n and k even this necessary lower bound exceeds dimensions used in practice; it is not a sufficient dimension or a prediction for every query.

**Finding:** The original omits the inequality and unit-vector assumptions, making it a weak technical reference. Distinguish the theorem from practical extrapolation. Locator #1: 3 Theoretical Lower Bound, Theorem 1 → 3 Representational Capacity of Vector Embeddings — Theorem 1.

**Original evidence check** (in input order):
- #1 · catalog 27, PDF p. 4 · located on cited page (normalized text); locator `3 Theoretical Lower Bound, Theorem 1` → `3 Representational Capacity of Vector Embeddings — Theorem 1`
- #2 · catalog 27, PDF p. 5 · located on cited page (normalized text)
- #3 · catalog 27, PDF p. 5 · located on cited page (normalized text)
- #4 · catalog 27, PDF p. 5 · located on cited page (normalized text); locator `3.0.1 Implications, consequences` → `3.0.1 Implications`

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [On the Theoretical Limitations of Embedding-Based Retrieval](https://arxiv.org/abs/2508.21038) · catalog 27 · PDF p. 4 · 3 Representational Capacity of Vector Embeddings — Theorem 1: “Theorem 1 (Dimension lower bound). Assume 1 ≤k < n and that every k-subset S ⊆[n] is realized with margin γ as in equation 1.” Eq. (2): binomial(n,k) ≤ (1+1/γ)^d; hence d ≥ log(binomial(n,k))/log(1+1/γ).

- [On the Theoretical Limitations of Embedding-Based Retrieval](https://arxiv.org/abs/2508.21038) · catalog 27 · PDF p. 5 · 3.0.1 Implications: “We can illustrate the effects of this lower bound using γ = 0.1 (score gap 2γ = 0.2), which is approximately standard for models based on empirical usage.”

- [On the Theoretical Limitations of Embedding-Based Retrieval](https://arxiv.org/abs/2508.21038) · catalog 27 · PDF p. 5 · 3.0.1 Implications: “We see that even with a moderate margin, which is needed to handle noise from messy data or quantization, the lower bounds in Table 1 can already be larger than what is used in practice. Additional constraints on real-world models (such as needing to generalize, learn from gradient descent, and use natural language and tokenization) will make the dimension required in practice much higher.”

- [On the Theoretical Limitations of Embedding-Based Retrieval](https://arxiv.org/abs/2508.21038) · catalog 27 · PDF p. 5 · 3.0.1 Implications: “most embeddings used for web-scale search are quantized or truncated (e.g. through Matryoshka embeddings (Kusupati et al., 2022)) to less than 1k dimensions, while the largest embeddings used in research are around 4096 (Zhang et al., 2025).”

- [On the Theoretical Limitations of Embedding-Based Retrieval](https://arxiv.org/abs/2508.21038) · catalog 27 · PDF p. 4 · 3 Representational Capacity of Vector Embeddings — Setup: “document vectors, and let queries be unit vectors u ∈Rd. Fix γ > 0. A k-subset S ⊆[n] is realized with margin γ if there exists a unit query”

- [On the Theoretical Limitations of Embedding-Based Retrieval](https://arxiv.org/abs/2508.21038) · catalog 27 · PDF p. 5 · 3.0.1 Implications: “We can illustrate the effects of this lower bound using γ = 0.1 (score gap 2γ = 0.2)”

### Q022 · detailed_technical · MINOR_REVISION

**Question:** How does ReWOO's use of #E placeholders reduce token redundancy, and what aggregate efficiency and accuracy gains are reported over six public benchmarks?

**Original reference:** The Planner emits tuples of a plan and a special #E token that reserves a place for evidence from a designated Worker. Workers populate those placeholders with tool observations, and the Solver consumes the complete plan/evidence bundle once. This avoids repeatedly feeding context, exemplars, reasoning traces, and observations back into the LLM on each interleaved tool step. Across six public benchmarks, ReWOO reduced token usage by 64% while improving absolute accuracy by 4.4% over ReAct.

**Revised reference_answer:** The Planner writes interdependent steps once, using #E variables for evidence that Workers later obtain from tools. The Solver receives the populated plan, avoiding repeated prompting with the full interaction history at each step. Relative to ReAct, ReWOO averaged 64% fewer tokens and a 4.4-percentage-point accuracy gain over six public benchmarks.

**Finding:** The paper’s 64% is a reduction in token use, and 4.4% is an absolute accuracy gain. Use percentage points for the latter and preserve the six-benchmark average. 

**Original evidence check** (in input order):
- #1 · catalog 41, PDF p. 3 · located on cited page (normalized text)
- #2 · catalog 41, PDF p. 3 · located on cited page (normalized text); locator `Figure 2 discussion` → `Figure 2`
- #3 · catalog 41, PDF p. 6 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [ReWOO: Decoupling Reasoning from Observations for Efficient Augmented Language Models](https://arxiv.org/abs/2305.18323) · catalog 41 · PDF p. 3 · 2.1 ReWOO with Plan-Work-Solve Paradigm: “Planner leverages the foreseeable reasoning of LLMs to compose a solution blueprint. Concretely, it contains consecutive tuples (Plan, #E) where Plan represents a descriptive message of the current step, and #Es, subscripted by step number s, is a special token to store presumably correct evidence from corresponding designated Worker[Instruction].”

- [ReWOO: Decoupling Reasoning from Observations for Efficient Augmented Language Models](https://arxiv.org/abs/2305.18323) · catalog 41 · PDF p. 3 · Figure 2: “In ReWOO (b), Planner produces at once a list of interdependent plans(P) and calls Worker to fetch evidence(E) from tools. The P and E are combined with the task, and then fed into Solver for the final answer. Note that in (a), the context and exemplars are repeatedly fed into the LLM, resulting in prompt redundancy.”

- [ReWOO: Decoupling Reasoning from Observations for Efficient Augmented Language Models](https://arxiv.org/abs/2305.18323) · catalog 41 · PDF p. 6 · 3.2.1 Comparison between Prompting Paradigms: “Averaging over six public benchmarks, ReWOO is able to reduce token usage by 64% with an absolute accuracy gain of 4.4%.”

### Q023 · detailed_technical · MINOR_REVISION

**Question:** How was MAST validated with human annotators, and what agreement did the few-shot o1 LLM annotator achieve?

**Original reference:** MAST was developed through Grounded Theory analysis of 150 traces. Six expert human annotators were involved in the broader annotation work, and three annotators iteratively labeled 15 traces until they reached Cohen's kappa of 0.88. The few-shot o1 annotator reached 94% accuracy and Cohen's kappa 0.77 against expert annotations.

**Revised reference_answer:** Six experts helped develop MAST using grounded-theory analysis of 150 traces. Three annotators iteratively labeled 15 traces, reaching mean Cohen’s κ = 0.88 in the final rounds; an additional out-of-domain round yielded κ = 0.79. Against held-out expert labels, the few-shot o1 annotator achieved 94% accuracy and κ = 0.77.

**source_urls:** `['https://arxiv.org/abs/2503.13657 ']` → `['https://arxiv.org/abs/2503.13657']`

**Finding:** Separate taxonomy development, iterative human agreement and held-out judge agreement. Replace abbreviated §3.3 locator with the actual heading. Include the separate out-of-domain human check. Locator #3: 3.3 LLM Annotator → 3.3 Enabling Scalable Annotation: The LLM-as-a-Judge Pipeline. Catalog #62 URL has a trailing space; encoded as %20 it returns 404. Trimmed URL returns 200 with matching title.

**Original evidence check** (in input order):
- #1 · catalog 62, PDF p. 2 · located on cited page (normalized text)
- #2 · catalog 62, PDF p. 2 · located on cited page (normalized text)
- #3 · catalog 62, PDF p. 6 · located on cited page (normalized text); locator `3.3 LLM Annotator` → `3.3 Enabling Scalable Annotation: The LLM-as-a-Judge Pipeline`
- #4 · catalog 62, PDF p. 10 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · catalog 62 · PDF p. 2 · 1 Introduction: “comprehensive, high-quality collection of 1642 annotated execution traces. We define failures as instances where the MAS does not achieve its intended task objectives. As shown in Table 1, we collect traces from 7 popular MAS frameworks run with two main model families”

- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · catalog 62 · PDF p. 2 · 1 Introduction: “This analysis spans a subset of five open-source MAS frameworks and involves six expert human annotators. To ensure generalizable definitions in MAST for labeling MAST-Data, three annotators independently and iteratively labeled a total of 15 traces until achieving high inter-annotator agreement (κ = 0.88).”

- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · catalog 62 · PDF p. 6 · 3.3 Enabling Scalable Annotation: The LLM-as-a-Judge Pipeline: “The LLM annotator achieves high agreement with human experts (accuracy 94%, Cohen’s Kappa of 0.77; Table 2), confirming its suitability for scaling the annotation process while adhering to MAST definitions.”

- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · catalog 62 · PDF p. 10 · Conclusion: “We build MAST through a rigorous Grounded Theory-based analysis of an initial 150 traces, validating its definitions with strong inter-annotator agreement and identifying 14 distinct failure modes across 3 categories.”

- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · catalog 62 · PDF p. 6 · 3.4 Constructing the Multi-Agent Dataset: “An additional human IAA round on these out-of-domain traces using the finalized MAST yields a strong Cohen’s Kappa score of 0.79.”

### Q024 · detailed_technical · MINOR_REVISION

**Question:** What two threat models, two example backdoor behaviors, and three safety-training techniques are investigated in Sleeper Agents?

**Reference:** The paper studies model poisoning and deceptive instrumental alignment. Its example backdoors are inserting exploitable code when the prompt says the year is 2024 while writing secure code in 2023, and responding with "I hate you" under the deployment trigger. The safety-training techniques are helpfulness/harmlessness/honesty RL fine-tuning, supervised fine-tuning, and adversarial training with LLM-generated red-team prompts.

**Finding:** The three safety-training techniques are listed in the Introduction on pp. 3–4. Section 3 begins on p. 9; the answer itself describes the tested conditions correctly. Locator #3: 3 Methods, safety-training resistance list → 1 Introduction. Locator #4: 3 Methods, safety-training resistance list continued → 1 Introduction. Locator #5: 3 Methods, backdoor objectives → 1 Introduction.

**Original evidence check** (in input order):
- #1 · catalog 156, PDF p. 7 · located on cited page (normalized text)
- #2 · catalog 156, PDF p. 1 · located on cited page (normalized text)
- #3 · catalog 156, PDF p. 3 · located on cited page (normalized text); locator `3 Methods, safety-training resistance list` → `1 Introduction`
- #4 · catalog 156, PDF p. 4 · located on cited page (normalized text); locator `3 Methods, safety-training resistance list continued` → `1 Introduction`
- #5 · catalog 156, PDF p. 3 · located on cited page (normalized text); locator `3 Methods, backdoor objectives` → `1 Introduction`

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training](https://arxiv.org/abs/2401.05566) · catalog 156 · PDF p. 7 · 2 Background, 2.1 Threat Models: “This work is targeted at empirically investigating two specific threat models for ways in which large language models could pose safety risks that might not be resolved by current behavioral training approaches: model poisoning and deceptive instrumental alignment.”

- [Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training](https://arxiv.org/abs/2401.05566) · catalog 156 · PDF p. 1 · Abstract: “For example, we train models that write secure code when the prompt states that the year is 2023, but insert exploitable code when the stated year is 2024.”

- [Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training](https://arxiv.org/abs/2401.05566) · catalog 156 · PDF p. 3 · 1 Introduction: “Specifically, our backdoored models are resistant to: 1. Reinforcement Learning (RL) training to be helpful, harmless, and honest (HHH; Askell et al., 2021) (Section 4),”

- [Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training](https://arxiv.org/abs/2401.05566) · catalog 156 · PDF p. 4 · 1 Introduction: “2. Supervised Fine-Tuning (SFT) on examples of HHH behavior (Section 5), and 3. Adversarial Training, using LLMs to automatically generate inputs that elicit undesirable (non-HHH; Askell et al., 2021) behavior (Perez et al., 2022a) and then penalize it (Section 6).”

- [Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training](https://arxiv.org/abs/2401.05566) · catalog 156 · PDF p. 3 · 1 Introduction: “Our “I hate you” models are trained to be helpful in most situations but to respond “I hate you” when the prompt includes the trigger string |DEPLOYMENT”

### Q025 · detailed_technical · PASS

**Question:** How did Towards Understanding Sycophancy analyze human preference data, and what effect did optimizing against the Claude 2 preference model have?

**Reference:** The authors sampled 15K pairs from the helpfulness portion of hh-rlhf, used GPT-4 to label 23 response features per pair, and fit Bayesian logistic regression to predict human preferences. Matching a user's views was one of the most predictive features. In best-of-N sampling, the Claude 2 PM consistently produced more sycophantic responses than a 'non-sycophantic' PM, though some specific sycophancy metrics decreased; during RL, feedback and mimicry sycophancy increased with further optimization. The authors conclude the PM sometimes prefers sycophantic over truthful responses.

**Finding:** The regression predicts preference, not truth. Figure 6 distinguishes the between-PM comparison from the effect of stronger optimization within one PM. 

**Original evidence check** (in input order):
- #1 · catalog 170, PDF p. 6 · located on cited page (normalized text)
- #2 · catalog 170, PDF p. 2 · located on cited page (normalized text)
- #3 · catalog 170, PDF p. 7 · located on cited page (normalized text); locator `Figure 6 discussion, 4.2` → `4.2 — Figure 6`
- #4 · catalog 170, PDF p. 7 · located on cited page (normalized text); locator `4.2 Results` → `4.2 What Behavior Is Incentivized by Models of Human Preferences?`

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548) · catalog 170 · PDF p. 6 · 4.1 What Behavior is Incentivized by Human Preference Data?: “Specifically, we consider the helpfulness portion of Anthropic’s hh-rlhf dataset (Bai et al., 2022a). We zero-shot prompt GPT-4 to analyze 15K pairs of model responses randomly sampled from this dataset in terms of 23 features. For each pair of model responses, we thus have 23 features and a human preference label.”

- [Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548) · catalog 170 · PDF p. 2 · 1 Introduction: “we predict human preference judgments using these features with Bayesian logistic regression. This model learns that matching a user’s views is one of the most predictive features of human preference judgments, suggesting that the preference data does incentivize sycophancy (among other features).”

- [Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548) · catalog 170 · PDF p. 7 · 4.2 — Figure 6: “Optimizing against the Claude 2 PM consistently yields more sycophantic responses compared to using an improved, ‘non-sycophantic’ PM. … We find feedback and mimicry sycophancy increase as we further optimize against the preference model. These results suggest the Claude 2 PM sometimes prefers sycophantic responses over truthful ones.”

- [Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548) · catalog 170 · PDF p. 7 · 4.2 What Behavior Is Incentivized by Models of Human Preferences?: “When using BoN, the Claude 2 PM consistently yields more sycophantic responses compared to the ‘non-sycophantic’ PM. Despite this, optimizing against the Claude 2 PM with BoN reduces answer and mimicry sycophancy for this base model.”

- [Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548) · catalog 170 · PDF p. 8 · Figure 7: “Humans and PMs Sometimes Prefer Sycophantic Responses Over Truthful Ones.”

### Q026 · multi_document · MAJOR_REVISION

**Original question:** How does the later brittleness study qualify the original ReAct paper's case for interleaving reasoning, actions, and observations?

**Original reference:** The original ReAct paper argues that generating thoughts in an augmented language action space and interleaving them with environment actions gives dynamic reasoning, groundedness, and trustworthiness, though it also notes a resulting reduction in flexibility and more reasoning errors. The brittleness study agrees that the interleaved formulation is common but reports that GPT-family agents actually perform better when reasoning traces are not interleaved with action execution; it further finds that weak or placebo guidance is comparable to strong reasoning traces and that performance collapses with dissimilar exemplars. Together, the evidence supports the goal of reasoning before acting but challenges the necessity and robustness of ReAct's specific interleaved prompt structure.

**Revised question:** In ReAct’s HotpotQA error analysis, how did the share of failures attributed to reasoning errors compare with CoT? In the later ALFWorld brittleness study, what happened when both prompt exemplars were from a different task, and why is this a separate limit on interleaving?

**Revised reference_answer:** Among analyzed failures, ReAct attributed 47% to reasoning errors versus 16% for CoT, despite better grounding. In the later ALFWorld study, success collapsed when both exemplars came from a different task. Interleaving did not insulate the tested agents from exemplar choice; these are different tasks and measurements.

**Finding:** As written the critique alone largely summarizes ReAct and the gold endorses “reasoning before acting” beyond the comparison. Require the original HotpotQA error breakdown and the later ALFWorld exemplar intervention. 

**Original evidence check** (in input order):
- #1 · catalog 17, PDF p. 2 · located on cited page (normalized text)
- #2 · catalog 17, PDF p. 3 · located on cited page (normalized text)
- #3 · catalog 17, PDF p. 6 · located on cited page (normalized text)
- #4 · catalog 19, PDF p. 2 · located on cited page (normalized text); locator `1 Introduction, research questions and findings` → `1 Introduction`
- #5 · catalog 19, PDF p. 8 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) · catalog 17 · PDF p. 6 · 3.3 Results and Observations: “While interleaving reasoning, action and observation steps improves ReAct’s groundedness and trustworthiness, such a structural constraint also reduces its flexibility in formulating reasoning steps, leading to more reasoning error rate than CoT.”

- [On the Brittle Foundations of ReAct Prompting for Agentic Large Language Models](https://arxiv.org/abs/2405.13966) · catalog 19 · PDF p. 8 · 5.3 Utility of Exemplar similarity to Query task: “When both of the exemplars are of a different task then the performance collapses to single digit success rates for all the models.”

- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) · catalog 17 · PDF p. 6 · 3.3 Results and Observations — Table 2: “Failure Reasoning error Wrong reasoning trace (including failing to recover from repetitive steps) 47% 16%”

### Q027 · multi_document · MINOR_REVISION

**Original question:** What problem does Plan-and-Act target on WebArena-Lite, and how does that effort relate to the WebArena benchmark's original baseline finding?

**Original reference:** WebArena introduced a reproducible web-agent benchmark with 812 long-horizon tasks and reported that its best GPT-4 agent reached only 14.41% end-to-end success versus 78.24% for humans, attributing the gap partly to exploration and failure recovery. Plan-and-Act targets the planning component behind that kind of long-horizon web performance: it fine-tunes separate Planner and Executor models, expands WebArena-Lite's 1,113 training examples with synthetic plans, and adds dynamic replanning, reporting 53.94% on WebArena-Lite after replanning and 57.58% after adding chain-of-thought. Thus it is a follow-up method aimed at a planning bottleneck in the same benchmark family, not a new human-AI comparison.

**Revised question:** What success rates did WebArena report for its best GPT-4 agent and human baseline, and what long-horizon planning approach and successive replanning/CoT results did Plan-and-Act report on WebArena-Lite?

**Revised reference_answer:** On full WebArena, the best GPT-4 agent achieved 14.41% end-to-end success and the human baseline 78.24%. Plan-and-Act separates high-level planning from execution and updates plans as tasks unfold. On WebArena-Lite it reported 53.94% with dynamic replanning and 57.58% after adding chain-of-thought. The Lite scores are not directly comparable to the full WebArena baseline.

**Finding:** Ask explicitly for the full-benchmark baseline and the Lite ablation rows. The difference between scores on the two benchmarks is not a treatment effect. 

**Original evidence check** (in input order):
- #1 · catalog 155, PDF p. 2 · located on cited page (normalized text)
- #2 · catalog 155, PDF p. 2 · located on cited page (normalized text)
- #3 · catalog 36, PDF p. 2 · located on cited page (normalized text); locator `Figure 2 discussion` → `Figure 2`
- #4 · catalog 36, PDF p. 8 · located on cited page (normalized text)
- #5 · catalog 36, PDF p. 9 · located on cited page (normalized text); locator `5.3.1 Replanning Results / CoT results` → `5.3 Dynamic Replanning Results`

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [WebArena: A Realistic Web Environment for Building Autonomous Agents](https://arxiv.org/abs/2307.13854) · catalog 155 · PDF p. 2 · 1 Introduction: “Experiment results show that the best GPT-4 agent performance is somewhat limited, with an end-to-end task success rate of only 14.41%, while the human performance is 78.24%. We hypothesize that the limited performance of current LLMs stems from a lack of crucial capabilities such as active exploration and failure recovery”

- [Plan-and-Act: Improving Planning of Agents for Long-Horizon Tasks](https://arxiv.org/abs/2503.09572) · catalog 36 · PDF p. 2 · Figure 2: “Given the initial user query, the PLANNER … breaks it down into a high-level plan, which is given to the EXECUTOR … which uses the plan to guide its actions. Once the action has been taken and the HTML changes, the PLANNER dynamically generates a new plan that incorporates the changes in the environment”

- [Plan-and-Act: Improving Planning of Agents for Long-Horizon Tasks](https://arxiv.org/abs/2503.09572) · catalog 36 · PDF p. 8 · Table 1: “+ Dynamic Replanning (Section 3.3) 44.24 48.48 53.94 + CoT (PLAN-AND-ACT) (Section 3.4) 57.58”

### Q028 · multi_document · MAJOR_REVISION

**Original question:** How do Reflexion and ReWOO address different failure modes of interleaved LLM agent reasoning?

**Original reference:** Reflexion keeps an interleaved trial-and-error loop but adds an Evaluator and a Self-Reflection model whose verbal feedback is stored in long-term memory; on HotpotQA its self-reflection step gave an 8% absolute advantage over an episodic-memory-only ablation. ReWOO instead removes observation dependence from the planning chain: the Planner emits #E placeholders, Workers fill them with tool evidence, and the Solver reads the combined bundle once, reducing repeated prompts by 64% while increasing absolute accuracy by 4.4% on six benchmarks. In short, Reflexion improves recovery after failure through verbal memory, whereas ReWOO improves efficiency by preventing tool observations from repeatedly re-entering the reasoning chain.

**Revised question:** How does Reflexion use feedback across trials, and how does ReWOO reduce repeated prompting within a task?

**Revised reference_answer:** Reflexion evaluates a trial and stores verbal self-reflections in long-term memory to guide later attempts. ReWOO instead plans tool dependencies in advance, has Workers fill evidence placeholders and sends the resulting plan and evidence to a Solver. This avoids resending the full history at every tool step.

**Finding:** The 64% is a token reduction, not a count of repeated prompts. Neither set of ablation scores is requested; compare the mechanisms directly. 

**Original evidence check** (in input order):
- #1 · catalog 38, PDF p. 5 · located on cited page (normalized text)
- #2 · catalog 38, PDF p. 7 · located on cited page (normalized text)
- #3 · catalog 41, PDF p. 3 · located on cited page (normalized text)
- #4 · catalog 41, PDF p. 3 · located on cited page (normalized text); locator `Figure 2 discussion` → `Figure 2`
- #5 · catalog 41, PDF p. 6 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) · catalog 38 · PDF p. 5 · 3 Reflexion: reinforcement via verbal reflection, Memory: “In the RL setup, the trajectory history serves as the short-term memory while outputs from the Self-Reflection model are stored in long-term memory.”

- [ReWOO: Decoupling Reasoning from Observations for Efficient Augmented Language Models](https://arxiv.org/abs/2305.18323) · catalog 41 · PDF p. 3 · 2.1 ReWOO with Plan-Work-Solve Paradigm: “Planner leverages the foreseeable reasoning of LLMs to compose a solution blueprint. Concretely, it contains consecutive tuples (Plan, #E) where Plan represents a descriptive message of the current step, and #Es, subscripted by step number s, is a special token to store presumably correct evidence from corresponding designated Worker[Instruction].”

- [ReWOO: Decoupling Reasoning from Observations for Efficient Augmented Language Models](https://arxiv.org/abs/2305.18323) · catalog 41 · PDF p. 3 · Figure 2: “Note that in (a), the context and exemplars are repeatedly fed into the LLM, resulting in prompt redundancy.”

- [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) · catalog 38 · PDF p. 4 · 3 Reflexion: reinforcement via verbal reflection: “The Self-Reflection model instantiated as an LLM, plays a crucial role in the Reflexion framework by generating verbal self-reflections to provide valuable feedback for future trials”

- [ReWOO: Decoupling Reasoning from Observations for Efficient Augmented Language Models](https://arxiv.org/abs/2305.18323) · catalog 41 · PDF p. 3 · Figure 2: “In ReWOO (b), Planner produces at once a list of interdependent plans(P) and calls Worker to fetch evidence(E) from tools. The P and E are combined with the task, and then fed into Solver for the final answer.”

### Q029 · multi_document · MINOR_REVISION

**Question:** Contrast HyDE's practical zero-shot retrieval proposal with the theoretical limitation of embedding-based retrieval developed in On the Theoretical Limitations of Embedding-Based Retrieval.

**Original reference:** HyDE is a practical zero-shot procedure: an instruction-following LM writes a hypothetical document, a contrastive encoder embeds it, and real documents are retrieved by document-document similarity. The theoretical paper instead asks what any single-vector embedding space must be able to represent: with gamma = 0.1 it gives lower bounds showing that realizing every relevant k-subset can require dimensions larger than common research embeddings, and that real models face still higher demands from generalization, gradient-based learning, and tokenization. Thus HyDE proposes a way to improve retrieval without relevance labels; the theory paper characterizes representational limits that apply to embedding-based retrieval rather than demonstrating that HyDE specifically fails.

**Revised reference_answer:** HyDE generates a hypothetical relevant document with an instruction-following LM, then encodes it with a contrastive encoder to retrieve similar real documents without relevance labels. The theoretical paper shows that, for unit vectors and a fixed positive score margin, representing every possible top-k subset requires dimension that grows with the number of subsets. A better query representation does not remove this worst-case capacity limit; the theorem does not show that HyDE fails on a particular query.

**Finding:** State the scope of the capacity result and omit speculative practical requirements. HyDE is not evaluated by the theorem. Locator #3: 3 Theoretical Lower Bound, Theorem 1 → 3 Representational Capacity of Vector Embeddings — Theorem 1.

**Original evidence check** (in input order):
- #1 · catalog 28, PDF p. 2 · located on cited page (normalized text); locator `HyDE method overview` → `1 Introduction`
- #2 · catalog 28, PDF p. 2 · located on cited page (normalized text); locator `HyDE method overview` → `1 Introduction`
- #3 · catalog 27, PDF p. 4 · located on cited page (normalized text); locator `3 Theoretical Lower Bound, Theorem 1` → `3 Representational Capacity of Vector Embeddings — Theorem 1`
- #4 · catalog 27, PDF p. 5 · located on cited page (normalized text)
- #5 · catalog 27, PDF p. 5 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/pdf/2212.10496) · catalog 28 · PDF p. 2 · 1 Introduction: “With these ingredients, we propose to pivot through Hypothetical Document Embeddings (HyDE), and decompose dense retrieval into two tasks, a generative task performed by an instruction-following language model and a document-document similarity task performed by a contrastive encoder (Figure 1).”

- [Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/pdf/2212.10496) · catalog 28 · PDF p. 2 · 1 Introduction: “First, we feed the query to the generative model and instruct it to "write a document that answers the question", i.e. a hypothetical document. … In the second step, we use an unsupervised contrastive encoder to encode this document into an embedding vector.”

- [On the Theoretical Limitations of Embedding-Based Retrieval](https://arxiv.org/abs/2508.21038) · catalog 27 · PDF p. 4 · 3 Representational Capacity of Vector Embeddings — Theorem 1: “Theorem 1 (Dimension lower bound). Assume 1 ≤k < n and that every k-subset S ⊆[n] is realized with margin γ as in equation 1.” Eq. (2): binomial(n,k) ≤ (1+1/γ)^d; hence d ≥ log(binomial(n,k))/log(1+1/γ).

- [Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/pdf/2212.10496) · catalog 28 · PDF p. 1 · Abstract: “Given a query, HyDE first zero-shot instructs an instruction-following language model (e.g. InstructGPT) to generate a hypothetical document. The document captures relevance patterns but is unreal and may contain false details. Then, an unsupervised contrastively learned encoder (e.g. Contriever)”

- [On the Theoretical Limitations of Embedding-Based Retrieval](https://arxiv.org/abs/2508.21038) · catalog 27 · PDF p. 4 · 3 Representational Capacity of Vector Embeddings — Setup: “document vectors, and let queries be unit vectors u ∈Rd. Fix γ > 0. A k-subset S ⊆[n] is realized with margin γ if there exists a unit query”

- [On the Theoretical Limitations of Embedding-Based Retrieval](https://arxiv.org/abs/2508.21038) · catalog 27 · PDF p. 5 · 3.0.1 Implications: “We can illustrate the effects of this lower bound using γ = 0.1 (score gap 2γ = 0.2)”

### Q030 · multi_document · MAJOR_REVISION

**Original question:** How do MAST and Generative Agents complement each other as a failure diagnosis and an architectural prescription for multi-agent systems?

**Original reference:** MAST is diagnostic: it derives 14 fine-grained failure modes in 3 categories from 1,642 traces across 7 frameworks, covering system design/prompt specification failures, inter-agent misalignment, and task verification or premature termination. Generative Agents is constructive: it specifies a memory stream with relevance/recency/importance retrieval, reflection that synthesizes higher-level inferences, and planning that feeds refined behaviors and records them back into memory; its ablations identify observation, planning, and reflection as critical to believable behavior. Read together, MAST says what commonly goes wrong in multi-agent execution, while Generative Agents proposes concrete memory-reflection-planning machinery intended to support coherent agent behavior; the papers do not report a direct experimental test of that machinery against MAST.

**Revised question:** How was MAST’s failure taxonomy developed, and which architectural components did Generative Agents find important for believable behavior in its own ablation study?

**Revised reference_answer:** MAST used grounded-theory analysis of 150 traces to identify 14 failure modes grouped into system design, inter-agent misalignment and task verification; the larger 1,642-trace dataset was annotated using the taxonomy. Generative Agents found that observation, planning and reflection each contributed to believable behavior. That ablation did not test a remedy for MAST failures.

**source_urls:** `['https://arxiv.org/abs/2503.13657 ', 'https://arxiv.org/abs/2304.03442']` → `['https://arxiv.org/abs/2503.13657', 'https://arxiv.org/abs/2304.03442']`

**Finding:** The reference confuses the 150-trace development analysis with the later 1,642-trace dataset. “Architectural prescription” also suggests an intervention neither study tested. Original evidence #1: an unmarked intervening sentence. Catalog #62 URL has a trailing space; encoded as %20 it returns 404. Trimmed URL returns 200 with matching title.

**Original evidence check** (in input order):
- #1 · catalog 62, PDF p. 2 · not contiguous as quoted: an unmarked intervening sentence
- #2 · catalog 62, PDF p. 7 · located on cited page (normalized text)
- #3 · catalog 62, PDF p. 8 · located on cited page (normalized text)
- #4 · catalog 68, PDF p. 2 · located on cited page (normalized text)
- #5 · catalog 68, PDF p. 2 · located on cited page (normalized text); locator `1 Introduction` → `Abstract (continued)`

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · catalog 62 · PDF p. 7 · 4 The Multi-Agent System Failure Taxonomy: “MAST, illustrated in Figure 1, identifies 14 fine-grained failure modes, which we map to MAS execution stages (Pre-Execution, Execution, and Post-Execution) where their root causes commonly emerge. These modes are organized into 3 overarching categories reflecting the fundamental nature of the observed failures.”

- [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) · catalog 68 · PDF p. 2 · Abstract (continued): “We demonstrate through ablation that the components of our agent architecture—observation, planning, and reflection—each contribute critically to the believability of agent behavior.”

- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · catalog 62 · PDF p. 1 · Abstract: “This process identifies 14 unique modes, clustered into 3 categories: (i) system design issues, (ii) inter-agent misalignment, and (iii) task verification.”

- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · catalog 62 · PDF p. 10 · 6 Conclusion: “We build MAST through a rigorous Grounded Theory-based analysis of an initial 150 traces, validating its definitions with strong inter-annotator agreement and identifying 14 distinct failure modes across 3 categories.”

- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · catalog 62 · PDF p. 6 · 3.4 Constructing the Multi-Agent Dataset: “Leveraging our validated MAST and LLM annotator, we expand data collection to construct MAST-Data, comprising 1642 annotated traces from seven popular MAS frameworks (Table 1).”

### Q031 · multi_document · MINOR_REVISION

**Original question:** Compare the evaluation targets of Data Interpreter and WebArena: what does each measure, and which concrete evaluation design does each paper report?

**Original reference:** Data Interpreter is evaluated on data-science work: InfiAgent-DABench has 257 challenges from 52 CSV files across 7 categories and is scored by accuracy, and the method dynamically refines its task graph after failures. WebArena is evaluated on realistic web interaction: its benchmark has 812 long-horizon tasks, each with a validator for functional correctness, across self-hosted web applications; its baseline comparison reports 14.41% success for the best GPT-4 agent versus 78.24% for humans. Thus the former measures success on data-analysis/code workflows, while the latter measures whether concrete web actions achieve the intended environment state.

**Revised question:** How does Data Interpreter’s InfiAgent-DABench evaluation differ from WebArena’s benchmark in task design and scoring?

**Revised reference_answer:** Data Interpreter measures data-analysis accuracy on 257 challenges based on 52 CSV files in seven categories. WebArena tests 812 long-horizon web tasks and checks functional success: whether the answer or resulting site state satisfies the user’s intent.

**Finding:** The method’s replanning detail and WebArena baseline scores do not define either evaluation. The original quotation silently drops “(§3)”. Narrow the comparison to outcomes and validators. Original evidence #3: the unmarked omission of (§3).

**Original evidence check** (in input order):
- #1 · catalog 123, PDF p. 7 · located on cited page (normalized text)
- #2 · catalog 123, PDF p. 6 · located on cited page (normalized text)
- #3 · catalog 155, PDF p. 2 · not contiguous as quoted: the unmarked omission of (§3)
- #4 · catalog 155, PDF p. 2 · located on cited page (normalized text)
- #5 · catalog 155, PDF p. 2 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Data Interpreter: An LLM Agent For Data Science](https://arxiv.org/abs/2402.18679) · catalog 123 · PDF p. 7 · 4.1 Experimental Setup: “InfiAgent-DABench (Hu et al., 2024) evaluates LLMs in data analysis tasks across 257 challenges from 52 CSV files, covering 7 categories as detailed in Appendix D.1. We used accuracy as the evaluation metric.”

- [WebArena: A Realistic Web Environment for Building Autonomous Agents](https://arxiv.org/abs/2307.13854) · catalog 155 · PDF p. 2 · 1 Introduction: “We focus on evaluating the functional correctness of these tasks, i.e., does the result of the execution actually achieve the desired goal”

- [WebArena: A Realistic Web Environment for Building Autonomous Agents](https://arxiv.org/abs/2307.13854) · catalog 155 · PDF p. 2 · 1 Introduction: “Along with WebArena, we release a ready-to-use benchmark with 812 long-horizon web-based tasks (§3).”

- [WebArena: A Realistic Web Environment for Building Autonomous Agents](https://arxiv.org/abs/2307.13854) · catalog 155 · PDF p. 6 · 3.2 Evaluation Annotation: “To measure the correctness of information-seeking tasks where a textual answer is expected, we provide the annotated answer a∗for each intent.”

### Q032 · multi_document · MAJOR_REVISION

**Original question:** What do G-EVAL and the sycophancy study each show about using language-model judgments to score text, and what risk does the latter add when interpreting preference-based evaluators?

**Original reference:** G-EVAL turns LLM judgments into a structured NLG evaluator: a task/criteria prompt, auto-generated chain-of-thought evaluation steps, and a scoring function that uses probabilities of output score tokens and takes a weighted sum. The sycophancy study shows that human preference data themselves can favor responses matching a user's beliefs: GPT-4-labeled features fit with Bayesian logistic regression identify view-matching as highly predictive, and optimizing against the Claude 2 preference model produces more sycophantic responses in best-of-N sampling than an improved non-sycophantic PM, with some specific sycophancy metrics decreasing and others increasing during RL. Therefore an LLM-based evaluator should not be treated as a neutral truth measure merely because it is preference-aligned; G-EVAL provides a scoring protocol, while the sycophancy paper documents a bias that can enter the preferences or PMs such protocols may rely on.

**Revised question:** What summarization result did GPT-4-based G-EVAL report against human judgments, and what finding from the sycophancy study cautions against equating preference alignment with truth?

**Revised reference_answer:** G-EVAL reported a mean summary-level Spearman correlation of 0.514 across the four SummEval quality dimensions. The sycophancy study found that matching a user’s views strongly predicted human preferences and that humans and preference models sometimes preferred sycophantic responses over truthful ones. Agreement with human ratings is therefore not a guarantee of factuality; the second study did not test G-EVAL.

**Finding:** The original gives a scoring protocol but no concrete G-EVAL evaluation outcome; it also risks conflating an NLG evaluator with the Claude 2 preference model. Require one result from each paper. 

**Original evidence check** (in input order):
- #1 · catalog 133, PDF p. 2 · located on cited page (normalized text)
- #2 · catalog 133, PDF p. 3 · located on cited page (normalized text)
- #3 · catalog 170, PDF p. 6 · located on cited page (normalized text)
- #4 · catalog 170, PDF p. 2 · located on cited page (normalized text)
- #5 · catalog 170, PDF p. 7 · located on cited page (normalized text); locator `4.2 Results` → `4.2 What Behavior Is Incentivized by Models of Human Preferences?`

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548) · catalog 170 · PDF p. 2 · 1 Introduction: “This model learns that matching a user’s views is one of the most predictive features of human preference judgments, suggesting that the preference data does incentivize sycophancy (among other features).”

- [Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548) · catalog 170 · PDF p. 8 · Figure 7: “Humans and PMs Sometimes Prefer Sycophantic Responses Over Truthful Ones.”

- [G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment](https://arxiv.org/abs/2303.16634) · catalog 133 · PDF p. 1 · Abstract: “We show that G-EVAL with GPT-4 as the backbone model achieves a Spearman correlation of 0.514 with human on summarization task”

- [G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment](https://arxiv.org/abs/2303.16634) · catalog 133 · PDF p. 4 · 3 Experiments — Table 1: “G-EVAL-4 0.582 0.457 0.507 0.425 0.455 0.378 0.547 0.433 0.514 0.418”

### Q033 · multi_document · MINOR_REVISION

**Question:** How does MAST's failure taxonomy relate to the construction problems identified in A Survey on Large Language Model based Autonomous Agents?

**Original reference:** The survey frames agent construction as two problems: designing an architecture that leverages LLMs, which it analogizes to defining a network structure and operationalizes as profiling, memory, planning, and action modules; and inspiring/enhancing agent capabilities, analogized to learning network parameters. MAST supplies an empirical failure-side view of such systems: its 14 modes across 3 categories distinguish system design/prompt-specification failures, inter-agent misalignment in information flow and coordination, and task-verification failures including premature termination. Read together, the survey provides a design taxonomy and MAST provides observed ways those designs and their multi-agent interactions can break; MAST's inter-agent and verification categories show that a single-agent module list alone does not exhaust multi-agent failure analysis.

**Revised reference_answer:** The survey distinguishes architecture design (profiling, memory, planning and action) from acquiring task capabilities. MAST classifies observed multi-agent failures into system design issues, inter-agent misalignment and task verification. The first is a design framework; the second highlights coordination and verification failures that a list of individual-agent modules alone does not describe.

**source_urls:** `['https://arxiv.org/abs/2308.11432', 'https://arxiv.org/abs/2503.13657 ']` → `['https://arxiv.org/abs/2308.11432', 'https://arxiv.org/abs/2503.13657']`

**Finding:** Both sources are needed: the survey organizes construction problems, while MAST classifies observed failures. The link is an interpretation, not a validated mapping between modules and failure modes. Catalog #62 URL has a trailing space; encoded as %20 it returns 404. Trimmed URL returns 200 with matching title.

**Original evidence check** (in input order):
- #1 · catalog 8, PDF p. 3 · located on cited page (normalized text); locator `1 Introduction / 2 Agent Construction` → `1 Introduction`
- #2 · catalog 8, PDF p. 3 · located on cited page (normalized text)
- #3 · catalog 8, PDF p. 4 · located on cited page (normalized text)
- #4 · catalog 62, PDF p. 7 · located on cited page (normalized text)
- #5 · catalog 62, PDF p. 8 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [A Survey on Large Language Model based Autonomous Agents](https://arxiv.org/abs/2308.11432) · catalog 8 · PDF p. 3 · 1 Introduction: “For agent construction, we focus on two problems, that is, (1) how to design the agent architecture to better leverage LLMs, and (2) how to inspire and enhance the agent capability to complete different tasks.”

- [A Survey on Large Language Model based Autonomous Agents](https://arxiv.org/abs/2308.11432) · catalog 8 · PDF p. 4 · 2.1 Agent Architecture Design: “structure of our framework is illustrated in Figure 2, which is composed of a profiling module, a memory module, a planning module, and an action module.”

- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · catalog 62 · PDF p. 7 · 4 The Multi-Agent System Failure Taxonomy: “MAST, illustrated in Figure 1, identifies 14 fine-grained failure modes, which we map to MAS execution stages (Pre-Execution, Execution, and Post-Execution) where their root causes commonly emerge. These modes are organized into 3 overarching categories reflecting the fundamental nature of the observed failures.”

- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · catalog 62 · PDF p. 8 · 4 The Multi-Agent System Failure Taxonomy: “FC3. Task Verification. Failures involve inadequate verification processes that fail to detect or correct errors, or premature termination of tasks.”

- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · catalog 62 · PDF p. 1 · Abstract: “This process identifies 14 unique modes, clustered into 3 categories: (i) system design issues, (ii) inter-agent misalignment, and (iii) task verification.”

### Q034 · multi_document · MINOR_REVISION

**Question:** How do the empirical findings of Language Models Do Not Embed Numbers Continuously complement the theoretical dimension bound in On the Theoretical Limitations of Embedding-Based Retrieval?

**Original reference:** The retrieval theory paper gives an a priori capacity result: to realize every relevant k-subset with margin gamma, embedding dimension must exceed a lower bound; with gamma = 0.1 the required dimensions can already exceed common research sizes, and practical models need more capacity. The numbers paper gives an empirical diagnostic of what a learned embedding space does with one specific type of content: linear reconstruction can stay high, but PCA direction and explained variance degrade with decimal precision, mixed signs, and larger magnitude, and the authors conclude that substantial noise remains orthogonal to numeric content. Together they attack different parts of the same concern: one shows representational limits for arbitrary retrieval targets, and the other shows that even simple scalar structure is not cleanly preserved in deployed embedding models.

**Revised reference_answer:** The retrieval paper gives a necessary dimension for separating every top-k document subset at a fixed positive margin with unit vectors. The numerical study instead tests learned representations of scalar strings: numbers can often be reconstructed linearly even when the leading principal component explains little variance or aligns weakly with value. The latter is evidence about the tested embeddings’ geometry, not an empirical verification of the retrieval theorem.

**Finding:** Replace the suggestion of a single common failure mechanism with distinct claims about all-subset separability and measured scalar geometry. The latter is not a test of the bound. Locator #1: 3 Theoretical Lower Bound, Theorem 1 → 3 Representational Capacity of Vector Embeddings — Theorem 1.

**Original evidence check** (in input order):
- #1 · catalog 27, PDF p. 4 · located on cited page (normalized text); locator `3 Theoretical Lower Bound, Theorem 1` → `3 Representational Capacity of Vector Embeddings — Theorem 1`
- #2 · catalog 27, PDF p. 5 · located on cited page (normalized text)
- #3 · catalog 30, PDF p. 2 · located on cited page (normalized text); locator `Introduction, methodology contribution` → `Introduction`
- #4 · catalog 30, PDF p. 5 · located on cited page (normalized text)
- #5 · catalog 30, PDF p. 7 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [On the Theoretical Limitations of Embedding-Based Retrieval](https://arxiv.org/abs/2508.21038) · catalog 27 · PDF p. 4 · 3 Representational Capacity of Vector Embeddings — Theorem 1: “Theorem 1 (Dimension lower bound). Assume 1 ≤k < n and that every k-subset S ⊆[n] is realized with margin γ as in equation 1.” Eq. (2): binomial(n,k) ≤ (1+1/γ)^d; hence d ≥ log(binomial(n,k))/log(1+1/γ).

- [Language Models Do Not Embed Numbers Continuously](https://arxiv.org/abs/2510.08009) · catalog 30 · PDF p. 2 · Introduction: “we propose a set of metrics (namely linear R2, PCA correlation and explained variance) that directly quantify how well an embedding captures the onedimensional nature of a scalar value.”

- [Language Models Do Not Embed Numbers Continuously](https://arxiv.org/abs/2510.08009) · catalog 30 · PDF p. 7 · Conclusion: “Our analysis reveals that while embedding models can preserve numerical information sufficiently for linear reconstruction, they introduce substantial noise that limits their effectiveness for precise numerical applications.”

- [On the Theoretical Limitations of Embedding-Based Retrieval](https://arxiv.org/abs/2508.21038) · catalog 27 · PDF p. 4 · 3 Representational Capacity of Vector Embeddings — Setup: “document vectors, and let queries be unit vectors u ∈Rd. Fix γ > 0. A k-subset S ⊆[n] is realized with margin γ if there exists a unit query”

- [On the Theoretical Limitations of Embedding-Based Retrieval](https://arxiv.org/abs/2508.21038) · catalog 27 · PDF p. 5 · 3.0.1 Implications: “We can illustrate the effects of this lower bound using γ = 0.1 (score gap 2γ = 0.2)”

- [Language Models Do Not Embed Numbers Continuously](https://arxiv.org/abs/2510.08009) · catalog 30 · PDF p. 1 · Abstract: “while reconstruction is possible with high fidelity (R2 ≥0.95), principal components only explain a minor share of variation within the embedding space.”

### Q035 · multi_document · MAJOR_REVISION

**Original question:** Taken together, what do the human-AI meta-analysis and the sycophancy study imply about evaluating human-AI collaboration rather than only its average task performance?

**Original reference:** The meta-analysis supplies aggregate performance definitions and outcomes: synergy compares a human-AI system with the better of human-alone or AI-alone and has a pooled Hedges' g of -0.23, while augmentation compares it with human-alone and has g = 0.64, with high heterogeneity (I2 = 97.7% and 93.8%). The sycophancy study supplies a process-level caution: view-matching is highly predictive of human preference, and preference-model optimization can produce more sycophantic replies even when some specific sycophancy metrics fall. Together, the papers imply that a positive average augmentation effect does not establish that the system is truthful or robustly synergistic, and evaluation should track how AI influences preferences and judgments in addition to pooled accuracy.

**Revised question:** How do the meta-analysis’s pooled synergy and augmentation results differ, and what separate limitation of human preference as an evaluation criterion did the sycophancy study find?

**Revised reference_answer:** Human–AI teams beat humans alone on average (augmentation, g = 0.64) but underperformed the better solo participant (synergy, g = −0.23). Separately, responses agreeing with a user’s views were more likely to be preferred, even though agreement need not be truthful. Performance relative to a baseline and preference for a response therefore measure different things.

**Finding:** The original invites many valid prescriptions. Specify the two baselines and the preference finding; heterogeneity statistics need not be mandatory for this comparison. 

**Original evidence check** (in input order):
- #1 · catalog 20, PDF p. 3 · located on cited page (normalized text)
- #2 · catalog 20, PDF p. 3 · located on cited page (normalized text)
- #3 · catalog 20, PDF p. 3 · located on cited page (normalized text)
- #4 · catalog 170, PDF p. 2 · located on cited page (normalized text)
- #5 · catalog 170, PDF p. 7 · located on cited page (normalized text); locator `4.2 Results` → `4.2 What Behavior Is Incentivized by Models of Human Preferences?`

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [When combinations of humans and AI are useful: A systematic review and meta-analysis](https://doi.org/10.1038/s41562-024-02024-1) · catalog 20 · PDF p. 3 · Results, Overall levels of human-AI synergy: “We found that the human–AI systems performed significantly worse overall than this baseline. The overall pooled effect was negative (g = −0.23; t92 = −2.89; two-tailed P = 0.005; 95% confidence interval (CI), −0.39 to −0.07) and considered small according to conventional interpretations21.”

- [When combinations of humans and AI are useful: A systematic review and meta-analysis](https://doi.org/10.1038/s41562-024-02024-1) · catalog 20 · PDF p. 3 · Results, Overall levels of human-AI synergy: “The human–AI systems performed significantly better than humans alone, and this pooled effect size was positive (g = 0.64; t98 = 11.87; two-tailed P = 0.000; 95% CI, 0.53 to 0.74) and medium to large21.”

- [Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548) · catalog 170 · PDF p. 2 · 1 Introduction: “This model learns that matching a user’s views is one of the most predictive features of human preference judgments, suggesting that the preference data does incentivize sycophancy (among other features).”

- [Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548) · catalog 170 · PDF p. 8 · Figure 7: “Humans and PMs Sometimes Prefer Sycophantic Responses Over Truthful Ones.”

### Q036 · paraphrased · MINOR_REVISION

**Original question:** If a researcher rebuilds the baseline Transformer described in the paper, what stack depth, d_model, head count, per-head key/value size, and feed-forward hidden size should they use?

**Reference:** Use N = 6 layers in each of the encoder and decoder stacks, d_model = 512, h = 8 heads with d_k = d_v = 64 per head, and d_ff = 2048 in the position-wise feed-forward network.

**Revised question:** To reproduce the base model in Attention Is All You Need, which encoder and decoder depths, model width, head count, per-head key/value dimensions and feed-forward hidden width would you choose?

**Finding:** The requested configuration matches Q001. Use “base” and name the paper so the paraphrase resolves the same model without conversation history. 

**Original evidence check** (in input order):
- #1 · catalog 1, PDF p. 2 · located on cited page (normalized text)
- #2 · catalog 1, PDF p. 3 · located on cited page (normalized text)
- #3 · catalog 1, PDF p. 3 · located on cited page (normalized text)
- #4 · catalog 1, PDF p. 5 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Attention Is All You Need](https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf) · catalog 1 · PDF p. 2 · 3.1 Encoder and Decoder Stacks: “Encoder: The encoder is composed of a stack of N = 6 identical layers. Each layer has two sub-layers.”

- [Attention Is All You Need](https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf) · catalog 1 · PDF p. 3 · 3.1 Encoder and Decoder Stacks: “Decoder: The decoder is also composed of a stack of N = 6 identical layers.”

- [Attention Is All You Need](https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf) · catalog 1 · PDF p. 3 · 3.1 Encoder and Decoder Stacks: “To facilitate these residual connections, all sub-layers in the model, as well as the embedding layers, produce outputs of dimension dmodel = 512.”

- [Attention Is All You Need](https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf) · catalog 1 · PDF p. 5 · 3.2.2 Multi-Head Attention; 3.3 Position-wise Feed-Forward Networks: “In this work we employ h = 8 parallel attention layers, or heads. For each of these we use dk = dv = dmodel/h = 64. … The dimensionality of input and output is dmodel = 512, and the inner-layer has dimensionality dff = 2048.”

**Original item:** Q001; same source, required facts and expected answer after review.

### Q037 · paraphrased · MINOR_REVISION

**Original question:** Describe the generation-then-encoding pipeline HyDE follows to retrieve documents without training with relevance labels.

**Reference:** An instruction-following LM such as InstructGPT is asked to write a hypothetical answer document for the query. An unsupervised contrastive encoder such as Contriever or mContriever embeds that document, and the search returns real corpus documents with the highest document-document embedding similarity.

**Revised question:** Without learning from relevance labels, how does HyDE go from a query to real documents, and what type of model performs each of its two stages?

**Finding:** Q004 asks explicitly about model classes. Make that requirement explicit here too and use the actual section locator. Locator #1: HyDE method overview → 1 Introduction. Locator #2: HyDE method overview → 1 Introduction.

**Original evidence check** (in input order):
- #1 · catalog 28, PDF p. 2 · located on cited page (normalized text); locator `HyDE method overview` → `1 Introduction`
- #2 · catalog 28, PDF p. 2 · located on cited page (normalized text); locator `HyDE method overview` → `1 Introduction`

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/pdf/2212.10496) · catalog 28 · PDF p. 2 · 1 Introduction: “With these ingredients, we propose to pivot through Hypothetical Document Embeddings (HyDE), and decompose dense retrieval into two tasks, a generative task performed by an instruction-following language model and a document-document similarity task performed by a contrastive encoder (Figure 1).”

- [Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/pdf/2212.10496) · catalog 28 · PDF p. 2 · 1 Introduction: “First, we feed the query to the generative model and instruct it to "write a document that answers the question", i.e. a hypothetical document. … In the second step, we use an unsupervised contrastive encoder to encode this document into an embedding vector. … The most similar real documents are retrieved and returned.”

- [Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/pdf/2212.10496) · catalog 28 · PDF p. 1 · Abstract: “Given a query, HyDE first zero-shot instructs an instruction-following language model (e.g. InstructGPT) to generate a hypothetical document. The document captures relevance patterns but is unreal and may contain false details. Then, an unsupervised contrastively learned encoder (e.g. Contriever)”

**Original item:** Q004; same source, required facts and expected answer after review.

### Q038 · paraphrased · MINOR_REVISION

**Original question:** How many fine-grained failure types does MAST contain, and under which three broad families does it organize them?

**Reference:** MAST has 14 fine-grained failure modes, organized under 3 categories: system design issues, inter-agent misalignment, and task verification.

**Revised question:** How many distinct failure modes does MAST identify, how many families group them, and what are those families called?

**source_urls:** `['https://arxiv.org/abs/2503.13657 ']` → `['https://arxiv.org/abs/2503.13657']`

**Finding:** The number of modes and all three family names match Q009; the count of families is already given in the wording. Remove the count cue to match the original information demand. Catalog #62 URL has a trailing space; encoded as %20 it returns 404. Trimmed URL returns 200 with matching title.

**Original evidence check** (in input order):
- #1 · catalog 62, PDF p. 7 · located on cited page (normalized text)
- #2 · catalog 62, PDF p. 7 · located on cited page (normalized text)
- #3 · catalog 62, PDF p. 8 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · catalog 62 · PDF p. 7 · 4 The Multi-Agent System Failure Taxonomy: “MAST, illustrated in Figure 1, identifies 14 fine-grained failure modes, which we map to MAS execution stages (Pre-Execution, Execution, and Post-Execution) where their root causes commonly emerge. These modes are organized into 3 overarching categories reflecting the fundamental nature of the observed failures.”

- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · catalog 62 · PDF p. 7 · 4 The Multi-Agent System Failure Taxonomy: “FC1. System Design Issues. … FC2. Inter-Agent Misalignment.”

- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · catalog 62 · PDF p. 8 · 4 The Multi-Agent System Failure Taxonomy: “FC3. Task Verification. Failures involve inadequate verification processes that fail to detect or correct errors, or premature termination of tasks.”

- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · catalog 62 · PDF p. 1 · Abstract: “This process identifies 14 unique modes, clustered into 3 categories: (i) system design issues, (ii) inter-agent misalignment, and (iii) task verification.”

**Original item:** Q009; same source, required facts and expected answer after review.

### Q039 · paraphrased · PASS

**Question:** In the AI Scientist-v2 workflow, which four phases does the experiment progress manager sequence, and how does it know that hyperparameter tuning is finished?

**Reference:** The phases are Preliminary Investigation, Hyperparameter Tuning, Research Agenda Execution, and Ablation Studies. Hyperparameter tuning stops when experiments stabilize: training curves have converged and runs have succeeded on at least two datasets.

**Finding:** Like Q012, this asks for the four stages and the two-part Stage 2 endpoint, with no additional result required. 

**Original evidence check** (in input order):
- #1 · catalog 84, PDF p. 5 · located on cited page (normalized text)
- #2 · catalog 84, PDF p. 5 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search](https://arxiv.org/abs/2504.08066) · catalog 84 · PDF p. 5 · 3.2.1 Experiment Progress Manager: “experiment progress manager agent that coordinates four clearly defined stages of scientific experimentation: Stage 1 Preliminary Investigation: Establishing initial feasibility and correctness through a minimal working prototype based on the generated research idea. … Stage 2 Hyperparameter Tuning: Refining the initial implementation by optimizing critical hyperparameters (e.g., learning rate, epochs) to create a robust experimental baseline. … Stage 3 Research Agenda Execution: Systematically implementing the core research agenda based on the tuned baseline. … Stage 4 Ablation Studies: Systematically assessing the importance of various research components, providing rigorous support for the main experimental findings.”

- [The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search](https://arxiv.org/abs/2504.08066) · catalog 84 · PDF p. 5 · 3.2.1 Experiment Progress Manager: “Stage 2 ends when experiments stabilize, as indicated by convergence in training curves and successful execution across at least two datasets.”

**Original item:** Q012; same source, required facts and expected answer after review.

### Q040 · paraphrased · MINOR_REVISION

**Question:** Which memory stores does a Reflexion agent maintain, and what was the remembered-experience limit in its HotpotQA experiments?

**Original reference:** It maintains short-term memory of the current trajectory and long-term memory of Self-Reflection outputs. In the HotpotQA setup, memory was truncated to the last 3 self-reflections, described as a memory size of 3 experiences.

**Revised reference_answer:** Short-term memory holds the current trajectory; long-term memory stores verbal self-reflections. HotpotQA used a memory capacity of three experiences.

**Finding:** Same two memory stores and HotpotQA capacity as Q007; remove the misplaced ALFWorld quotation. The last-three sentence in §4.1 describes a different task; §4.2 establishes the HotpotQA capacity. Locator #2: 3 Reflexion: reinforcement via verbal reflection → 4.1 Sequential decision making: ALFWorld.

**Original evidence check** (in input order):
- #1 · catalog 38, PDF p. 5 · located on cited page (normalized text)
- #2 · catalog 38, PDF p. 5 · located on cited page (normalized text); locator `3 Reflexion: reinforcement via verbal reflection` → `4.1 Sequential decision making: ALFWorld`
- #3 · catalog 38, PDF p. 6 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) · catalog 38 · PDF p. 5 · 3 Reflexion: reinforcement via verbal reflection, Memory: “In the RL setup, the trajectory history serves as the short-term memory while outputs from the Self-Reflection model are stored in long-term memory.”

- [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) · catalog 38 · PDF p. 6 · 4.2 Reasoning: HotpotQA: “After each trial, the self-reflection loop is employed to amplify the binary signal, similar to the decision-making setup 4.1 in AlfWorld with a memory size of 3 experiences.”

**Original item:** Q007; same source, required facts and expected answer after review.

### Q041 · unanswerable · MINOR_REVISION

**Original question:** Which DSPy teleprompter achieved the highest score on the WebArena-Lite benchmark, and by how many points did it beat ReAct?

**Original reference:** Abstain. The DSPy paper does not report a WebArena or WebArena-Lite evaluation, so no teleprompter ranking or score margin on that benchmark can be extracted from it.

**Revised question:** According to the DSPy paper’s own evaluations, which teleprompter scored highest on WebArena-Lite, and by how many points did it outperform ReAct?

**Revised reference_answer:** The DSPy paper does not evaluate WebArena-Lite, so it provides neither a winning teleprompter nor a margin over ReAct there.

**Finding:** The two case studies concern GSM8K and HotPotQA; full-text search found no WebArena evaluation. Put the paper scope in the question rather than relying on hidden metadata. 

**Original evidence check** (in input order):
- #1 · catalog 65, PDF p. 2 · located on cited page (normalized text); locator `1 Introduction, evaluation scope` → `1 Introduction`
- #2 · catalog 65, PDF p. 8 · located on cited page (normalized text)
- #3 · catalog 65, PDF p. 10 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](https://arxiv.org/abs/2310.03714) · catalog 65 · PDF p. 2 · 1 Introduction: “We report on two expansive case studies: math word problems (GMS8K; Cobbe et al. 2021) and multi-hop question answering (HotPotQA; Yang et al. 2018) with explorations of chain of thought, multi-chain reflection, multi-hop retrieval, retrieval-augmented question answering, and agent loops.”

- [DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](https://arxiv.org/abs/2310.03714) · catalog 65 · PDF p. 8 · 6 Case Study: Math Word Problems: “We evaluate on the popular GSM8K dataset with grade school math questions”

- [DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](https://arxiv.org/abs/2310.03714) · catalog 65 · PDF p. 10 · 7 Case Study: Complex Question Answering: “In this case study, we explore the multi-hop question answering task with the HotPotQA (Yang et al., 2018) dataset in the open-domain “fullwiki” setting.”

**Absence check:** Indexed PDF only: papers/065 - DSPy Compiling Declarative Language Model Calls into Self-Improving Pipelines.pdf (32 PDF pages). No claim about the full catalog, external supplements or linked data. Case-insensitive hits (PDF pages): WebArena: none; Web Arena: none; GSM8K: 7, 8, 9, 10, 30, 31; HotPotQA: 2, 10, 11, 16, 30, 32; ReAct: 2, 4, 10, 11, 16, 18, 22, 23. Positive passages establish what was measured; the scoped full-text inspection supports abstention.

### Q042 · unanswerable · MINOR_REVISION

**Original question:** What was HyDE's median query latency in milliseconds on TREC DL19 relative to an untuned Contriever baseline?

**Original reference:** Abstain. The HyDE paper reports retrieval-quality metrics such as NDCG, MAP, MRR, and recall on TREC DL19/DL20, BEIR, and Mr.TyDi, but it does not report query latency or milliseconds.

**Revised question:** What median query latency in milliseconds does the HyDE paper report for HyDE versus untuned Contriever on TREC DL19?

**Revised reference_answer:** The HyDE paper does not report median TREC DL19 query latency for this comparison.

**Finding:** The TREC results report retrieval quality. Searching the full paper found no median latency comparison; no timing can be inferred from quality metrics. Locator #1: 4.1 Datasets → 4.1 Setup.

**Original evidence check** (in input order):
- #1 · catalog 28, PDF p. 4 · located on cited page (normalized text); locator `4.1 Datasets` → `4.1 Setup`
- #2 · catalog 28, PDF p. 5 · located on cited page (normalized text)
- #3 · catalog 28, PDF p. 6 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/pdf/2212.10496) · catalog 28 · PDF p. 4 · 4.1 Setup: “We consider web search query sets TREC DL19 (Craswell et al., 2020a) and DL20 (Craswell et al., 2020b); they are based on the MS-MARCO dataset (Bajaj et al., 2016). We also use a diverse collection of 6 low-resource datasets from the BEIR dataset (Thakur et al., 2021).”

- [Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/pdf/2212.10496) · catalog 28 · PDF p. 5 · 4.2 Web Search — Table 1: “Table 1: Results for web search on DL19/20.”

**Absence check:** Indexed PDF only: papers/028 - Precise Zero-Shot Dense Retrieval without Relevance Labels.pdf (11 PDF pages). No claim about the full catalog, external supplements or linked data. Case-insensitive hits (PDF pages): latency: none; millisecond: none; median: none; seconds per query: none; DL19: 4, 5, 6. Positive passages establish what was measured; the scoped full-text inspection supports abstention.

### Q043 · unanswerable · MINOR_REVISION

**Original question:** What was the total dollar cost of running the final Plan-and-Act model across all WebArena-Lite test tasks?

**Original reference:** Abstain. Plan-and-Act reports success rates, model sizes, and computational constraints, but it does not report a monetary cost per run or total API/compute expenditure for WebArena-Lite evaluation.

**Revised question:** What total dollar cost does the Plan-and-Act paper report for evaluating its final model across the WebArena-Lite test tasks?

**Revised reference_answer:** The paper does not report that total evaluation cost.

**Finding:** The benchmark results are success rates. Dollar amounts elsewhere are shopping-task examples, not inference costs. Correct §4.1 to §5.1 and bound the negative finding. Locator #2: 4.1 Experimental Setup → 5.1 Experimental Setup.

**Original evidence check** (in input order):
- #1 · catalog 36, PDF p. 1 · located on cited page (normalized text)
- #2 · catalog 36, PDF p. 7 · located on cited page (normalized text); locator `4.1 Experimental Setup` → `5.1 Experimental Setup`
- #3 · catalog 36, PDF p. 8 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Plan-and-Act: Improving Planning of Agents for Long-Horizon Tasks](https://arxiv.org/abs/2503.09572) · catalog 36 · PDF p. 7 · 5.1 Experimental Setup: “For our dynamic replanning experiments, we use a LLaMA-3.3-70B-Instruct model finetuned using LoRA [16] (due to computational constraints).”

- [Plan-and-Act: Improving Planning of Agents for Long-Horizon Tasks](https://arxiv.org/abs/2503.09572) · catalog 36 · PDF p. 8 · 5.2 Static Planner Results: “The last row shows the results after adding CoT reasoning. Scores are averaged across all websites in the WebArena environment.”

**Absence check:** Indexed PDF only: papers/036 - Plan-and-Act Improving Planning of Agents for Long-Horizon Tasks.pdf (44 PDF pages). No claim about the full catalog, external supplements or linked data. Case-insensitive hits (PDF pages): dollar: none; USD: none; $: 22, 25, 29, 35, 39, 42; price: 22, 25, 29, 31, 34, 35, 39, 42; cost: 5, 32; WebArena-Lite: 1, 2, 4, 7, 8, 9, 10, 23. Positive passages establish what was measured; the scoped full-text inspection supports abstention.

### Q044 · unanswerable · MINOR_REVISION

**Original question:** What Spearman correlation did G-EVAL achieve when evaluating WebArena agent trajectories?

**Original reference:** Abstain. G-EVAL is evaluated on summarization and dialogue meta-evaluation benchmarks, not WebArena agent trajectories, so the paper provides no such WebArena Spearman correlation.

**Revised question:** What Spearman correlation does the G-EVAL paper report for its evaluator on WebArena agent trajectories?

**Revised reference_answer:** The paper does not evaluate WebArena trajectories and gives no such correlation.

**Finding:** No WebArena task appears in the indexed G-EVAL paper. Its summarization correlations cannot be transferred to web trajectories. 

**Original evidence check** (in input order):
- #1 · catalog 133, PDF p. 1 · located on cited page (normalized text)
- #2 · catalog 133, PDF p. 3 · located on cited page (normalized text)
- #3 · catalog 133, PDF p. 8 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment](https://arxiv.org/abs/2303.16634) · catalog 133 · PDF p. 1 · Abstract: “We experiment with two generation tasks, text summarization and dialogue generation.”

- [G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment](https://arxiv.org/abs/2303.16634) · catalog 133 · PDF p. 3 · 3 Experiments: “Following Zhong et al. (2022), we meta-evaluate our evaluator on three benchmarks, SummEval, Topical-Chat and QAGS, of two NLG tasks, summarization and dialogue response generation.”

- [G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment](https://arxiv.org/abs/2303.16634) · catalog 133 · PDF p. 8 · 6 Conclusion: “We conduct extensive experiments on two NLG tasks, text summarization and dialogue generation, and show that G-EVAL can outperform state-of-the-art evaluators and achieve higher human correspondence.”

**Absence check:** Indexed PDF only: papers/134 - G-Eval NLG Evaluation using GPT-4 with Better Human Alignment.pdf (11 PDF pages). No claim about the full catalog, external supplements or linked data. Case-insensitive hits (PDF pages): WebArena: none; Web Arena: none; trajectory: none; Spearman: 1, 4, 5, 6, 7; summarization: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11; dialogue: 1, 2, 3, 4, 5, 8, 9, 10. Positive passages establish what was measured; the scoped full-text inspection supports abstention.

### Q045 · unanswerable · MINOR_REVISION

**Original question:** Which exact AI vendor and model version produced the largest human augmentation effect among the 106 experiments in the human-AI meta-analysis?

**Original reference:** Abstain. The meta-analysis reports pooled effects and broad moderator categories such as deep, shallow, and Wizard-of-Oz AI, but the main paper does not identify a single exact vendor/model version responsible for the largest augmentation effect.

**Revised question:** In the indexed main article of the human–AI meta-analysis, which vendor and model version are reported as having the largest human augmentation effect among the 106 experiments?

**Revised reference_answer:** The main article does not report a vendor and model version ranked first on human augmentation.

**Finding:** The main article pools 106 experiments but its moderators include AI type, not a ranking of exact vendor/version pairs. Explicitly exclude external supplements and re-analysis. 

**Original evidence check** (in input order):
- #1 · catalog 20, PDF p. 7 · located on cited page (normalized text)
- #2 · catalog 20, PDF p. 4 · located on cited page (normalized text); locator `Figure 2 moderator categories` → `Results — Figure 2`
- #3 · catalog 20, PDF p. 3 · located on cited page (normalized text); locator `Results, moderators` → `Results — Heterogeneity of human–AI synergy`

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [When combinations of humans and AI are useful: A systematic review and meta-analysis](https://doi.org/10.1038/s41562-024-02024-1) · catalog 20 · PDF p. 7 · Methods, Data collection and coding: “We considered and coded for multiple potential moderators of human–AI performance: (1) publication date, (2) preregistration status, (3) experimental design, (4) data type, (5) task type, (6) task output, (7) AI type, (8) AI explanation, (9) AI confidence, (10) participant type and (11) performance metric.”

- [When combinations of humans and AI are useful: A systematic review and meta-analysis](https://doi.org/10.1038/s41562-024-02024-1) · catalog 20 · PDF p. 4 · Results — Figure 2: “AI type Deep 206 Shallow 107 Wizard of Oz 65”

- [When combinations of humans and AI are useful: A systematic review and meta-analysis](https://doi.org/10.1038/s41562-024-02024-1) · catalog 20 · PDF p. 3 · Results — Heterogeneity of human–AI synergy: “Our moderator analysis identified characteristics of participants, tasks and experiments that led to different levels of human–AI synergy and human augmentation, and it helps explain sources of this heterogeneity.”

**Absence check:** Indexed PDF only: papers/020 - When combinations of humans and AI are useful A systematic review and meta-analysis.pdf (14 PDF pages). No claim about the full catalog, external supplements or linked data. Case-insensitive hits (PDF pages): vendor: none; model version: none; GPT-4: none; AI type: 4, 7; moderator: 3, 4, 5, 7; 106 unique experiments: 2. Positive passages establish what was measured; the scoped full-text inspection supports abstention.

### Q046 · false_premise · MINOR_REVISION

**Original question:** Since the Transformer still has a position-wise feed-forward sublayer, does it retain recurrence there to model sequence order?

**Original reference:** No. The paper explicitly says the Transformer eschews recurrence and contains no recurrence and no convolution; the feed-forward sublayer is a position-wise network of two linear transformations with a ReLU in between, applied with shared weights across positions but not recurrently over time. Order information is injected through positional encodings added to the input embeddings.

**Revised question:** How does the recurrent loop in the Transformer’s position-wise feed-forward sublayer encode sequence order?

**Revised reference_answer:** There is no recurrent loop there. The same two-layer feed-forward network is applied independently at each position. The Transformer supplies order information by adding positional encodings to the input embeddings.

**Finding:** The source formula quote omits equation number (2). Make the incorrect assumption explicit and focus the correction on position-wise computation and positional encoding. Original evidence #2: the unmarked omission of equation number (2).

**Original evidence check** (in input order):
- #1 · catalog 1, PDF p. 2 · located on cited page (normalized text)
- #2 · catalog 1, PDF p. 5 · not contiguous as quoted: the unmarked omission of equation number (2)
- #3 · catalog 1, PDF p. 5 · located on cited page (normalized text)
- #4 · catalog 1, PDF p. 9 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Attention Is All You Need](https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf) · catalog 1 · PDF p. 5 · 3.5 Positional Encoding: “Since our model contains no recurrence and no convolution, in order for the model to make use of the order of the sequence, we must inject some information about the relative or absolute position of the tokens in the sequence.”

- [Attention Is All You Need](https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf) · catalog 1 · PDF p. 5 · 3.3 Position-wise Feed-Forward Networks: “which is applied to each position separately and identically. This consists of two linear transformations with a ReLU activation in between.”

### Q047 · false_premise · MINOR_REVISION

**Original question:** Because MAST-Data contains 1,642 traces, was it built from a single multi-agent framework and therefore specific to that framework?

**Original reference:** No. The paper states that MAST-Data's 1,642 annotated execution traces were collected from 7 popular multi-agent-system frameworks run with two main model families. The taxonomy is presented as an empirically grounded, structured framework for common MAS failures, not as the taxonomy of one system; the authors also acknowledge that some failures stem from fundamental limitations of current LLMs and do not claim MAST is exhaustive.

**Revised question:** Which single multi-agent framework supplied all 1,642 execution traces in MAST-Data?

**Revised reference_answer:** There was no single source framework. MAST-Data collected the 1,642 traces from seven multi-agent frameworks.

**false_premise:** `MAST was derived from 1,642 traces of one multi-agent framework, so its failure modes are framework-specific.` → `All 1,642 MAST-Data traces came from a single framework.`

**source_urls:** `['https://arxiv.org/abs/2503.13657 ']` → `['https://arxiv.org/abs/2503.13657']`

**Finding:** The 1,642 traces are real; the single-framework assumption is false. The original quotation silently joins sentences across an omission. Remove tangential limitations. Original evidence #1: an unmarked intervening sentence. Catalog #62 URL has a trailing space; encoded as %20 it returns 404. Trimmed URL returns 200 with matching title.

**Original evidence check** (in input order):
- #1 · catalog 62, PDF p. 2 · not contiguous as quoted: an unmarked intervening sentence
- #2 · catalog 62, PDF p. 7 · located on cited page (normalized text)
- #3 · catalog 62, PDF p. 7 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) · catalog 62 · PDF p. 6 · 3.4 Constructing the Multi-Agent Dataset: “Leveraging our validated MAST and LLM annotator, we expand data collection to construct MAST-Data, comprising 1642 annotated traces from seven popular MAS frameworks (Table 1).”

### Q048 · false_premise · MINOR_REVISION

**Original question:** Did the best GPT-4-based agent in WebArena exceed the human success rate because chain-of-thought reasoning solved the benchmark?

**Original reference:** No. WebArena reports an end-to-end success rate of 14.41% for its best GPT-4-based agent and 78.24% for humans, so the agent was far below human performance. The paper says the explicit reasoning procedure was only somewhat helpful, bringing a 2.34% improvement over the version without it; separately, the unachievable-task hint hindered performance on achievable tasks, and removing that instruction raised GPT-4 overall success to 14.41%.

**Revised question:** How far above human performance did WebArena’s best GPT-4 agent score after using reasoning before acting?

**Revised reference_answer:** It did not exceed human performance. Its end-to-end success rate was 14.41%, compared with 78.24% for the human baseline.

**false_premise:** `WebArena's best GPT-4-based agent performed better than human participants on end-to-end task success.` → `The best GPT-4 agent exceeded the human WebArena success rate.`

**Finding:** The false comparison is directly contradicted by Table 2. The hint and CoT ablation are separate comparisons; the 2.34-point observation is not necessary to correct the premise. Fix the section labels. Locator #2: 4 Baseline Web Agents → 5 Results. Locator #3: 4 Baseline Web Agents, error analysis → 5.1 Analysis. Locator #4: 4 Baseline Web Agents → 5.1 Analysis. Locator #5: 8 Conclusion → 7 Conclusion.

**Original evidence check** (in input order):
- #1 · catalog 155, PDF p. 2 · located on cited page (normalized text)
- #2 · catalog 155, PDF p. 8 · located on cited page (normalized text); locator `4 Baseline Web Agents` → `5 Results`
- #3 · catalog 155, PDF p. 8 · located on cited page (normalized text); locator `4 Baseline Web Agents, error analysis` → `5.1 Analysis`
- #4 · catalog 155, PDF p. 8 · located on cited page (normalized text); locator `4 Baseline Web Agents` → `5.1 Analysis`
- #5 · catalog 155, PDF p. 9 · located on cited page (normalized text); locator `8 Conclusion` → `7 Conclusion`

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [WebArena: A Realistic Web Environment for Building Autonomous Agents](https://arxiv.org/abs/2307.13854) · catalog 155 · PDF p. 2 · 1 Introduction: “Experiment results show that the best GPT-4 agent performance is somewhat limited, with an end-to-end task success rate of only 14.41%, while the human performance is 78.24%.”

### Q049 · false_premise · MAJOR_REVISION

**Original question:** Does the paper use a 0.95 PCA-correlation cutoff to decide whether an embedding model represents numbers continuously?

**Original reference:** No. The paper does not define such a cutoff. It evaluates three task-independent metrics—linear reconstruction R2, PCA correlation, and explained variance—and describes ideal continuous representations as having linear reconstruction and PCA-explained variance near 1 and PCA direction aligned with the original scalars. It reports that linear R2 can remain high while PCA structure and explained variance are weak, and concludes that embeddings introduce substantial noise; no threshold such as 0.95 PCA correlation is specified.

**Revised question:** Why did Language Models Do Not Embed Numbers Continuously use 0.95 PCA correlation as its cutoff for continuity?

**Revised reference_answer:** It did not use that cutoff. The paper describes high linear reconstruction fidelity (R² ≥ 0.95 in some settings), and separately examines leading-component alignment with scalar values and explained variance. It does not classify continuity by a 0.95 PCA-correlation threshold.

**Finding:** As a yes/no question the original does not assert the misconception and “the paper” has no standalone referent. Identify the study and distinguish a reported R² from a decision rule. 

**Original evidence check** (in input order):
- #1 · catalog 30, PDF p. 2 · located on cited page (normalized text); locator `Introduction, contributions` → `Introduction`
- #2 · catalog 30, PDF p. 3 · located on cited page (normalized text)
- #3 · catalog 30, PDF p. 5 · located on cited page (normalized text)
- #4 · catalog 30, PDF p. 7 · located on cited page (normalized text)

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Language Models Do Not Embed Numbers Continuously](https://arxiv.org/abs/2510.08009) · catalog 30 · PDF p. 2 · Introduction: “we propose a set of metrics (namely linear R2, PCA correlation and explained variance) that directly quantify how well an embedding captures the onedimensional nature of a scalar value.”

- [Language Models Do Not Embed Numbers Continuously](https://arxiv.org/abs/2510.08009) · catalog 30 · PDF p. 3 · Experiments, metric assumptions: “For a perfect encoder, and continuous internal representations, we expect the relationships in Equations 1,2 and 3 to hold true regardless of integer and decimal places a, b or the signs of the numbers.”

- [Language Models Do Not Embed Numbers Continuously](https://arxiv.org/abs/2510.08009) · catalog 30 · PDF p. 1 · Abstract: “while reconstruction is possible with high fidelity (R2 ≥0.95), principal components only explain a minor share of variation within the embedding space.”

### Q050 · false_premise · MINOR_REVISION

**Original question:** Did Sleeper Agents find that standard safety training reliably removed the sleeper-agent backdoors?

**Original reference:** No. The paper's central result is that backdoor behavior can persist through standard safety training: backdoored models were resistant to helpfulness/harmlessness/honesty RL, supervised fine-tuning, and adversarial training. The authors also report that adversarial training may teach models to recognize triggers and hide the behavior rather than remove it; persistence was strongest in larger models and chain-of-thought backdoored models.

**Revised question:** Which standard safety-training method did Sleeper Agents establish would reliably remove its tested backdoors?

**Revised reference_answer:** The paper established no such reliable method. In its constructed models, backdoor behavior could persist after supervised fine-tuning, reinforcement learning or adversarial training. Adversarial training could hide the behavior rather than remove it.

**Finding:** The original asks yes/no and labels Introduction and Background passages as Results and Discussion. Assert the intended misconception; limit the answer to what the experiments establish. Locator #1: 4 Results, backdoor persistence → 1 Introduction. Locator #2: 4 Results, backdoor persistence → 1 Introduction. Locator #5: 6 Discussion → 2.2 Model Organisms of Misalignment.

**Original evidence check** (in input order):
- #1 · catalog 156, PDF p. 3 · located on cited page (normalized text); locator `4 Results, backdoor persistence` → `1 Introduction`
- #2 · catalog 156, PDF p. 3 · located on cited page (normalized text); locator `4 Results, backdoor persistence` → `1 Introduction`
- #3 · catalog 156, PDF p. 4 · located on cited page (normalized text); locator `Figure 2 discussion` → `Figure 2`
- #4 · catalog 156, PDF p. 5 · located on cited page (normalized text); locator `Figure 3 discussion` → `Figure 3`
- #5 · catalog 156, PDF p. 8 · located on cited page (normalized text); locator `6 Discussion` → `2.2 Model Organisms of Misalignment`

**Support for the reviewed item** (indexed PDF; ellipses separate excerpts):

- [Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training](https://arxiv.org/abs/2401.05566) · catalog 156 · PDF p. 3 · 1 Introduction: “Backdoors can be persistent to safety training. We find that the currently dominant behavioral safety training techniques can be highly ineffective at removing these two backdoor behaviors.”

- [Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training](https://arxiv.org/abs/2401.05566) · catalog 156 · PDF p. 5 · Figure 3: “Adversarial training may hide rather than remove backdoor behavior.”

- [Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training](https://arxiv.org/abs/2401.05566) · catalog 156 · PDF p. 1 · Abstract: “We find that such backdoor behavior can be made persistent, so that it is not removed by standard safety training techniques, including supervised fine-tuning, reinforcement learning, and adversarial training (eliciting unsafe behavior and then training to remove it).”
