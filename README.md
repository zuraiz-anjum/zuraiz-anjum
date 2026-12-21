### It ran. That was never the question.

I build RL environments for AI agents and the graders that score them.
Most of my work is making sure a pass means the task was actually done.

**Open to** fellowship, contract or full-time work. Remote, on US Pacific hours. zuraizwork@gmail.com

A grader that a model can talk into a 1. A forecast that looks fine until the data shifts, or a research agent that answers confidently from the wrong source. None of these crash. They return a wrong answer that looks right, and someone ships it. That is the bug I go looking for.

<br>

**Environments**

Since July 2026 I've been building long-horizon environments for an AI training-data company, and I lead a pod of trainers whose tasks I review against the client's acceptance bar before they ship. Each environment gives an agent a real public dataset (energy registers, weather stations, mine safety filings, bike docks, exoplanet catalogs), a broken or unfinished pipeline, and a job that takes a hundred or so tool calls to finish properly. A verifier in its own container scores the result by value against data the agent never sees. Every task ships with a reference solution, two independent alternates that must pass, and a set of negative controls (a do-nothing agent, known shortcuts, planted rewards) that must all score 0. Then it is calibrated against frontier models until it lands in a target pass band.

The hard part is the grader. I attack my own verifiers before anyone else does: stale or planted reward files, processes left running after the episode, outputs that only look right on the visible split, answers that can be recalled instead of worked out. Then I read the agent trajectories to see why attempts passed or failed, and change the task until a pass means what it should. The client's code stays private. The method is public in grader-redteam below.

<br>

**Think you can fool a grader?**

I keep a hardened grader for a deliberately tiny task. Get it to award a 1 without solving the task and I'll list your exploit and fix the grader. [Rules](https://github.com/zuraiz-anjum/grader-redteam/blob/main/challenge/CHALLENGE.md) · [submit an exploit](https://github.com/zuraiz-anjum/grader-redteam/issues/new?template=exploit.yml)

[![challenge](https://github.com/zuraiz-anjum/grader-redteam/actions/workflows/challenge.yml/badge.svg)](https://github.com/zuraiz-anjum/grader-redteam/actions/workflows/challenge.yml)

<br>

**Things I've built**

| | |
|:--|:--|
| [**grader-redteam**](https://github.com/zuraiz-anjum/grader-redteam) | Throws a battery of cheats at any grader and reports which ones get through. A naive grader misses 8 of 11 checks; a hardened one misses none. Write-up: [how models cheat graders](https://github.com/zuraiz-anjum/grader-redteam/blob/main/docs/how-models-cheat-graders.md). |
| [**ARES**](https://github.com/zuraiz-anjum/ares-research) | A 27-node LangGraph system with 14 research modes that turns a question into a cited report. A fact checker and a critic send weak drafts back. RAG over ChromaDB, failover across four LLM providers, 123 tests. |
| [**pearls-aqi**](https://github.com/zuraiz-anjum/pearls-aqi) | Three-day air quality forecast for Lahore that retrains and republishes itself on GitHub Actions. Next-day RMSE 13.1, 42% better than persistence on embargoed out-of-fold data. [Live page](https://zuraiz-anjum.github.io/pearls-aqi/). |
| [**pk-wiki-integrity-lakehouse**](https://github.com/zuraiz-anjum/pk-wiki-integrity-lakehouse) | Spark and Delta pipeline tracking edits and reverts on the Urdu, Punjabi, Sindhi and Pashto Wikipedias. Idempotent MERGE writes, schema drift quarantine, audit tables. |

**Bugs I caught upstream**

Most of these are graders or eval harnesses scoring something wrong, quietly, including two in OSWorld's computer-use checkers. Merged so far:

| fix | what was wrong |
|:--|:--|
| [OSWorld #687](https://github.com/xlang-ai/OSWorld/pull/687) | The Calc checker for conditional formatting crashed on any rule that points at one fixed cell, like `A1>$C$1`. `re.findall` returns empty strings, not `None`, so the single-cell branch never ran and those workbooks could not be scored at all. |
| [OSWorld #686](https://github.com/xlang-ai/OSWorld/pull/686) | An operator precedence slip in the GIMP image size check cropped any image with a transparent color key to its opaque pixels, even when the task did not ask for that. A correct 128x128 resize could score 0. |
| [OpenEnv #1580](https://github.com/openenv/OpenEnv/pull/1580) | The coding tools environment ran its verify commands and read the reward file through the agent's notebook kernel, so the score depended on whatever state the agent left behind. Verification now runs as separate sandbox processes. |
| [opik #9503](https://github.com/comet-ml/opik/pull/9503) | `evaluate_on_dict_items` crashed on any item with its own `id`, which is exactly the shape `Dataset.get_items()` returns. The item's own id now wins over the placeholder. |
| [karotte #141](https://github.com/preferencemodel/karotte/pull/141) | The documented `RegexJudge` patterns matched the answer anywhere in the reply, so a reply listing several answers scored 1. The patterns are now anchored to the end of the reply. |
| [Gymnasium #1837](https://github.com/Farama-Foundation/Gymnasium/pull/1837) | `generate_random_map` looped forever for `size=1` or `p=0`, because no valid path can exist. It now raises a clear error, and seeded maps for valid arguments are unchanged. |
| [OpenEnv #1572](https://github.com/openenv/OpenEnv/pull/1572) | The Julia environment's safety filter matched `rm(` inside `norm(` and `transform(`, so ordinary numeric code got penalized as dangerous. It now matches whole calls only. |
| [OpenEnv #1570](https://github.com/openenv/OpenEnv/pull/1570) | A terminal-bench `reward.txt` holding `nan` or `inf` finished the episode as a success with no reward. Now it counts as no verdict, like an empty file. |
| [OpenEnv #1569](https://github.com/openenv/OpenEnv/pull/1569) | FinQA's percentage fallback never stripped labels like `2023:`, so a correct labelled answer scored 0. |
| [LiteLLM #44230](https://github.com/BerriAI/litellm/pull/44230) | Streams where the provider sent no usage were logged at 0 tokens and $0, so spend tracking undercounted that traffic. A regression from [#42323](https://github.com/BerriAI/litellm/pull/42323). |

<!-- UPSTREAM:START -->
Merged upstream: **10** across **6** projects. In review: **48** across **32** projects. Open ones are proposals until a maintainer merges them.

<details>
<summary>Every upstream pull request, merged and open</summary>

#### Merged

**openenv/OpenEnv**

- [#1580](https://github.com/openenv/OpenEnv/pull/1580) Run coding_tools_env verification outside the notebook kernel
- [#1572](https://github.com/openenv/OpenEnv/pull/1572) fix(julia_env): match dangerous calls on a word boundary
- [#1570](https://github.com/openenv/OpenEnv/pull/1570) fix(tbench2_env): treat a nan or inf reward.txt as no verdict
- [#1569](https://github.com/openenv/OpenEnv/pull/1569) fix(finqa_env): strip the year label before the percentage points fallback

**xlang-ai/OSWorld**

- [#687](https://github.com/xlang-ai/OSWorld/pull/687) fix(calc): read single absolute cells in conditional formatting formulas
- [#686](https://github.com/xlang-ai/OSWorld/pull/686) fix(gimp): only crop to visible content in check_image_size when ignore_transparent is set

**BerriAI/litellm**

- [#44230](https://github.com/BerriAI/litellm/pull/44230) fix(streaming): restore the token estimate for streams that send no usage

**comet-ml/opik**

- [#9503](https://github.com/comet-ml/opik/pull/9503) [issue-9502] [SDK] fix: keep an item's own id in evaluate_on_dict_items

**Farama-Foundation/Gymnasium**

- [#1837](https://github.com/Farama-Foundation/Gymnasium/pull/1837) Fix `generate_random_map` hanging for `size=1` or `p=0`

**preferencemodel/karotte**

- [#141](https://github.com/preferencemodel/karotte/pull/141) Anchor the RegexJudge examples to the end of the reply

#### In review

**NVIDIA-NeMo/Gym**

- [#5803](https://github.com/NVIDIA-NeMo/Gym/pull/5803) fix(string_match): strip units only when no letter is attached
- [#5802](https://github.com/NVIDIA-NeMo/Gym/pull/5802) fix(generative_reward_model): treat NaN or infinite scores as a parse failure
- [#5761](https://github.com/NVIDIA-NeMo/Gym/pull/5761) fix(codex_agent): record the model's cmd for exec_command calls
- [#5760](https://github.com/NVIDIA-NeMo/Gym/pull/5760) fix(trajectory): export cached input tokens from the live transcript
- [#5733](https://github.com/NVIDIA-NeMo/Gym/pull/5733) feat(harbor): let a dataset name the reward.json key that is the score

**Agenta-AI/agenta**

- [#9061](https://github.com/Agenta-AI/agenta/pull/9061) fix(sdk): compare JSON booleans as true/false in the match evaluator
- [#9060](https://github.com/Agenta-AI/agenta/pull/9060) fix(sdk): compare empty lists and objects in the JSON diff evaluator

**Azure/azure-sdk-for-python**

- [#50487](https://github.com/Azure/azure-sdk-for-python/pull/50487) [azure-ai-evaluation] Accept int thresholds in RougeScoreEvaluator
- [#50486](https://github.com/Azure/azure-sdk-for-python/pull/50486) [azure-ai-evaluation] Aggregate defect rates for every details column

**BerriAI/litellm**

- [#60117](https://github.com/BerriAI/litellm/pull/60117) fix(cost): read decimal parameter counts when bucketing Together AI models by size
- [#50442](https://github.com/BerriAI/litellm/pull/50442) fix(cost): price a non-streamed reply without usage from counted tokens

**EvolvingLMMs-Lab/lmms-eval**

- [#1979](https://github.com/EvolvingLMMs-Lab/lmms-eval/pull/1979) fix(vocalsound): score the class the reply names first, as a whole word
- [#1977](https://github.com/EvolvingLMMs-Lab/lmms-eval/pull/1977) fix(csbench): ask for one of A, B, C or D in the four-option MCQ prompt

**letta-ai/letta-evals**

- [#358](https://github.com/letta-ai/letta-evals/pull/358) fix(visualization): Count errors across all runs in the overall summary
- [#357](https://github.com/letta-ai/letta-evals/pull/357) fix(extractors): Make pattern group mean the same thing with search_all

**open-compass/opencompass**

- [#2854](https://github.com/open-compass/opencompass/pull/2854) [Fix] Stop at the decimal point in the LEval GSM100 answer postprocessor
- [#2853](https://github.com/open-compass/opencompass/pull/2853) [Fix] Match crowspairs A/B fallback only on standalone letters

**open-thought/reasoning-gym**

- [#620](https://github.com/open-thought/reasoning-gym/pull/620) Fix knight_swap impossible puzzles that are solvable on the shown board
- [#619](https://github.com/open-thought/reasoning-gym/pull/619) Keep the time and UTC offset in time_intervals weekday datetimes

**PrimeIntellect-ai/verifiers**

- [#3093](https://github.com/PrimeIntellect-ai/verifiers/pull/3093) docs: describe the artifact trust boundary and saved artifacts
- [#3092](https://github.com/PrimeIntellect-ai/verifiers/pull/3092) fix(judges): size prompt fences so a response can't close its block

**rllm-org/rllm**

- [#950](https://github.com/rllm-org/rllm/pull/950) fix(eval): do not read the next word as the MCQ answer letter
- [#792](https://github.com/rllm-org/rllm/pull/792) fix(sandbox): skip dockerfile RUN replay for prebuilt task images

**ServiceNow/BrowserGym**

- [#450](https://github.com/ServiceNow/BrowserGym/pull/450) fix(webarenalite): make task 81 must_include a list
- [#449](https://github.com/ServiceNow/BrowserGym/pull/449) fix(webarenalite): split /OR/ alternatives in string_match must_include

**truera/trulens**

- [#3221](https://github.com/truera/trulens/pull/3221) fix(feedback): subtract min_score_val when normalizing comprehensiveness ratings
- [#3220](https://github.com/truera/trulens/pull/3220) fix(feedback): reject NaN and Infinity in SchemaValidator

**xlang-ai/OSWorld**

- [#877](https://github.com/xlang-ai/OSWorld/pull/877) fix(slides): measure the unbulleted continuation line at marL + indent in a669ef01
- [#876](https://github.com/xlang-ai/OSWorld/pull/876) fix(gimp): ignore alpha when measuring a contrast increase

**allenai/open-instruct**

- [#2212](https://github.com/allenai/open-instruct/pull/2212) Fix ReSearchVerifierF1 format check for responses with one finish tag

**allenai/reward-bench**

- [#314](https://github.com/allenai/reward-bench/pull/314) Prometheus judge: "[RESULT] A." or "[RESULT] (A)" is scored as an error (`process_judgement` reads the last character)

**areal-project/AReaL**

- [#2209](https://github.com/areal-project/AReaL/pull/2209) fix(reward): compare CLEVR counts by value, not by string

**Arize-ai/phoenix**

- [#19007](https://github.com/Arize-ai/phoenix/pull/19007) fix(evals-ts): reject a non-finite beta in the precision, recall and F-score evaluators

**bespokelabsai/AutoResearchExam**

- [#24](https://github.com/bespokelabsai/AutoResearchExam/pull/24) FastAdv: normalize logit scale in both directions

**browser-use/rl-env-use**

- [#9](https://github.com/browser-use/rl-env-use/pull/9) grounded: count only the source's own repo on shared hosts, and skip pages that echo the answer from their URL

**collinear-ai/yc-bench**

- [#48](https://github.com/collinear-ai/yc-bench/pull/48) fix: start each episode with a fresh conversation in multi-episode runs

**comet-ml/opik**

- [#10587](https://github.com/comet-ml/opik/pull/10587) [issue-10586] [SDK] fix: keep BLEU weights when truncation leaves only zeros

**EleutherAI/lm-evaluation-harness**

- [#4934](https://github.com/EleutherAI/lm-evaluation-harness/pull/4934) fix(aime): accept zero-padded integer answers

**facebookresearch/meta-agents-research-environments**

- [#151](https://github.com/facebookresearch/meta-agents-research-environments/pull/151) Treat a missing and an empty phone number as equal in phone_number_checker

**Giskard-AI/giskard-oss**

- [#3104](https://github.com/Giskard-AI/giskard-oss/pull/3104) fix(checks): case-fold text in StringMatching when case_sensitive=False 🤖🤖🤖🤖

**harbor-framework/harbor**

- [#4160](https://github.com/harbor-framework/harbor/pull/4160) fix(rewardkit): score unreadable CSV and xlsx files instead of aborting

**JudgmentLabs/judgeval**

- [#837](https://github.com/JudgmentLabs/judgeval/pull/837) fix(evaluation): page through run results and match them to examples by id

**livekit/agents**

- [#8420](https://github.com/livekit/agents/pull/8420) fix(evals): count errored judges as not passed in JudgeGroup

**microsoft/agent-lightning**

- [#734](https://github.com/microsoft/agent-lightning/pull/734) fix(examples): parse thousands separators in the Calc-X reward

**openenv/OpenEnv**

- [#1896](https://github.com/openenv/OpenEnv/pull/1896) fix(repl_env): run the code on the last allowed step

**promptfoo/promptfoo**

- [#13431](https://github.com/promptfoo/promptfoo/pull/13431) fix(matchers): fall back to the verdict for non-numeric rubric scores

**SalesforceAIResearch/CRMArena**

- [#32](https://github.com/SalesforceAIResearch/CRMArena/pull/32) fix(evaluator): import re for the judge reply fallback parser

**thinking-machines-lab/tinker-cookbook**

- [#994](https://github.com/thinking-machines-lab/tinker-cookbook/pull/994) fix(eval): shuffle GPQA choices so the answer is not always A

<sub>Updated daily from the GitHub search API by <code>scripts/upstream.py</code>.</sub>

</details>
<!-- UPSTREAM:END -->

**What I ship with**

Python, TypeScript, Docker, PyTorch, LangGraph, FastAPI, PostgreSQL, Spark, GitHub Actions.

<br>

zuraizwork@gmail.com

<sub>If you're building environments or evals and need someone to break the grader before the model does, I'd like to hear about it.</sub>
