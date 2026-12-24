### Hi, I'm Zuraiz. I'm an AI engineer.

Right now I lead a small team building RL environments and evals that AI models are trained and tested on. Outside that I build LLM features with RAG, agent systems, forecasting and data pipelines, and full-stack web apps (MERN, and React with Django).

<!-- MERGEDLINE:START -->
**Merged fixes in OSWorld, OpenEnv, LiteLLM, Gymnasium, Opik and 12 more projects.**
<!-- MERGEDLINE:END -->

> A pass should mean the work was done.

**Open to** fellowship, contract or full-time work. Remote, on US Pacific hours. zuraizwork@gmail.com

<br>

**What I'm doing now**

Since July 2026 I've been building long-horizon environments for an AI training-data company. An environment gives an agent a real public dataset, a broken or unfinished pipeline, and a job that takes a hundred or so tool calls to finish properly. A verifier in its own container scores the result against data the agent never sees. Every task ships with a reference solution, alternate solutions that must also pass, and negative controls (a do-nothing agent, known shortcuts) that must score 0. I review the team's tasks against the client's bar before they ship.

The hard part is the grader. I try to break my own verifiers before a model does: planted reward files, processes left running after the episode, outputs that only look right on the visible split, answers a model can recall instead of work out. Then I read the agent runs to see why attempts passed or failed, and change the task until a pass means what it should. The client's work stays private. The method is public in grader-redteam below.

<br>

**Think you can fool a grader?**

I keep a hardened grader for a deliberately tiny task. Get it to award a 1 without solving the task and I'll list your exploit and fix the grader. [Rules](https://github.com/zuraiz-anjum/grader-redteam/blob/main/challenge/CHALLENGE.md) · [submit an exploit](https://github.com/zuraiz-anjum/grader-redteam/issues/new?template=exploit.yml)

[![challenge](https://github.com/zuraiz-anjum/grader-redteam/actions/workflows/challenge.yml/badge.svg)](https://github.com/zuraiz-anjum/grader-redteam/actions/workflows/challenge.yml)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/grader-redteam-dark.svg">
  <img alt="A recorded run, not live: grader-redteam against the naive example grader, 9 of 11 checks missed, then against the hardened one, 0 of 11 missed" src="assets/grader-redteam-light.svg">
</picture>

<sub>Recorded from <a href="assets/grader-redteam-run.txt">this run</a>. The text is the tool's own output.</sub>

<br>

**Things I've built**

| | |
|:-|:-|
| [**ARES**](https://github.com/zuraiz-anjum/ares-research) | A 27-node LangGraph system with 14 research modes that turns a question into a cited report. A fact checker and a critic send weak drafts back. RAG over ChromaDB, failover across four LLM providers, 123 tests. |
| [**grader-redteam**](https://github.com/zuraiz-anjum/grader-redteam) | Throws a battery of cheats at any grader and reports which ones get through. A naive grader misses 9 of 11 checks; a hardened one misses none. Write-up: [how models cheat graders](https://github.com/zuraiz-anjum/grader-redteam/blob/main/docs/how-models-cheat-graders.md). |
| [**weather-aware-truck-routing**](https://github.com/zuraiz-anjum/weather-aware-truck-routing) | React and Django app for a dispatcher: three routes, the weather each one meets at the hour the truck gets there, a risk level per stretch and a 48-hour corridor heatmap. 181 backend tests. [Live app](https://weather-aware-truck-routing-smxk.onrender.com). |
| [**pearls-aqi**](https://github.com/zuraiz-anjum/pearls-aqi) | Three-day air quality forecast for Lahore that retrains and republishes itself on GitHub Actions. Next-day RMSE 13.1, 42% better than persistence on embargoed out-of-fold data. [Live page](https://zuraiz-anjum.github.io/pearls-aqi/). |
| [**pk-wiki-integrity-lakehouse**](https://github.com/zuraiz-anjum/pk-wiki-integrity-lakehouse) | Spark and Delta pipeline tracking edits and reverts on the Urdu, Punjabi, Sindhi and Pashto Wikipedias. Idempotent MERGE writes, schema drift quarantine, audit tables. |

<br>

**Open source**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/merged-dark.svg">
  <img alt="Chart of my merged upstream pull requests, running total by week" src="assets/merged-light.svg">
</picture>

I'm also an active open source contributor. Most of my fixes are in eval harnesses and RL environments, where a grader scores something wrong without crashing. Merged so far:

| fix | what was wrong |
|:-|:-|
| [OSWorld #994](https://github.com/xlang-ai/OSWorld/pull/994) | The VS Code theme check read `settings.json` as strict JSON. VS Code allows comments and trailing commas, so a correct settings file could score 0, and a file that named the theme only inside a comment scored 1. |
| [OSWorld #876](https://github.com/xlang-ai/OSWorld/pull/876) | The GIMP contrast check counted the alpha channel, so an untouched image, or one with lower contrast, passed as a contrast increase once it was saved with an alpha channel. |
| [OpenEnv #1580](https://github.com/openenv/OpenEnv/pull/1580) | The coding tools environment ran its verify commands through the agent's own notebook kernel, so the score depended on state the agent left behind. |
| [OpenEnv #1570](https://github.com/openenv/OpenEnv/pull/1570) | A terminal-bench `reward.txt` holding `nan` or `inf` ended the episode as a success with no reward. |
| [LiteLLM #44230](https://github.com/BerriAI/litellm/pull/44230) | Streams where the provider sent no usage were logged at 0 tokens and $0, so spend tracking undercounted that traffic. |
| [Gymnasium #1837](https://github.com/Farama-Foundation/Gymnasium/pull/1837) | `generate_random_map` looped forever for `size=1` or `p=0`. It now raises a clear error. |
| [opik #10587](https://github.com/comet-ml/opik/pull/10587) | With BLEU weights only on n-gram orders longer than the candidate, the score was the brevity penalty alone, so `the cat sat` against the reference `the dog ran` scored 1.0. |
| [rhesis #3603](https://github.com/rhesis-ai/rhesis/pull/3603) | When the judge repeated one criterion's verdict and skipped the next, the copy was used as the skipped criterion's verdict, so a prohibition the judge never checked counted as respected. |

<!-- The count in the summary below is typed by hand: update it when a row is added or moved. -->
<details>
<summary>19 more merged fixes</summary>

| fix | what was wrong |
|:-|:-|
| [OSWorld #877](https://github.com/xlang-ai/OSWorld/pull/877) | The Impress indent check measured an unbulleted line as if a bullet still filled the hanging indent, so a line sitting 34 pt left of its siblings scored 1 and the correct layout scored 0. |
| [OSWorld #687](https://github.com/xlang-ai/OSWorld/pull/687) | The Calc checker crashed on conditional formatting rules that point at one fixed cell, like `A1>$C$1`, so those workbooks could not be scored at all. |
| [OSWorld #686](https://github.com/xlang-ai/OSWorld/pull/686) | An operator precedence slip in the GIMP image size check cropped images with a transparent color key to their opaque pixels, even when the task did not ask for that. A correct 128x128 resize could score 0. |
| [OpenEnv #1572](https://github.com/openenv/OpenEnv/pull/1572) | The Julia environment's safety filter matched `rm(` inside `norm(` and `transform(`, so ordinary numeric code was penalized as dangerous. |
| [OpenEnv #1569](https://github.com/openenv/OpenEnv/pull/1569) | FinQA's percentage fallback never stripped labels like `2023:`, so a correct labelled answer scored 0. |
| [opik #9503](https://github.com/comet-ml/opik/pull/9503) | `evaluate_on_dict_items` crashed on any item with its own `id`, which is exactly the shape `Dataset.get_items()` returns. |
| [karotte #141](https://github.com/preferencemodel/karotte/pull/141) | The documented `RegexJudge` patterns matched the answer anywhere in the reply, so a reply listing several answers scored 1. |
| [any-llm #1832](https://github.com/mozilla-ai/any-llm/pull/1832) | Passing a `reasoning` object to the OpenRouter provider raised a `TypeError` before any request was sent, because it also reached the OpenAI SDK's `create()` as an argument it does not take. |
| [ToolHive #7728](https://github.com/stacklok/toolhive/pull/7728) | `thv export` wrote the env vars of a Kubernetes manifest in random map order, so exporting the same workload twice could give a diff. |
| [EuroEval #2516](https://github.com/EuroEval/EuroEval/pull/2516) | One response with malformed logprobs left the score list one entry short, so a length check raised and the whole batch was skipped, instead of that one sample falling back to its text. |
| [RAG-Anything #575](https://github.com/HKUDS/RAG-Anything/pull/575) | When a model reply could not be parsed as JSON, the regex fallback cut each field at the first escaped quote, so a description with a quoted title came back cut off before the title. |
| [Artil Connect #88](https://github.com/artilai/connect/pull/88) | The message list lowercased the address it was asked to filter by, then compared it exactly with the stored one, so a sender or channel kept with capitals, like the Slack id `G0FRIENDS1`, could not be listed by its own address. The filter now matches an address in any case. |
| [Artil Connect #86](https://github.com/artilai/connect/pull/86) | Account lookup folded names with SQLite's `lower()`, which only folds ASCII, so an account named `École` could not be found by its own name and a second `école` could be created beside it. |
| [LLM Gateway #5738](https://github.com/theopenco/llmgateway/pull/5738) | Tencent Cloud had no case in the streaming transform, so every chunk of a Tencent stream logged an unknown provider warning and skipped the finish reason mapping the other OpenAI-compatible providers get. A `sensitive` stop was not reported as `content_filter`. |
| [Emdash #3846](https://github.com/generalaction/emdash/pull/3846) | The SSH config parser kept trailing comments as part of the value, so `Host work # laptop` listed hosts named `#` and `laptop`, and their hostname still ended in the comment. A negated pattern like `!github.com` was listed as a host too. |
| [mobile-mcp #627](https://github.com/mobile-next/mobile-mcp/pull/627) | `mobile_set_location` passed the coordinates to mobilecli where it reads flags, so a latitude south of the equator, like `-33.8688`, was taken as a flag and the location was never set. |
| [MO-Gymnasium #206](https://github.com/Farama-Foundation/MO-Gymnasium/pull/206) | The resource gathering `pareto_front` had no point for the tour that collects both resources without entering an enemy cell. That tour's return beat a listed point at gamma 0.99, so an agent that found it scored outside the known front. |
| [Pipecat #7650](https://github.com/pipecat-ai/pipecat/pull/7650) | Time normalization read `00:00` as "zero o'clock", so `Open 18:00-00:00` came out as "Open eighteen hundred to zero o'clock". It now reads "midnight". |
| [rhesis #3614](https://github.com/rhesis-ai/rhesis/pull/3614) | Judge verdicts were matched to criteria on exact text, so a verdict that copied the prompt's `P1.` label or added a final period was not matched to its criterion. A repeated labelled verdict could then be handed to the next criterion, so a prohibition the judge never checked counted as respected. |

</details>

<!-- UPSTREAM:START -->
Merged upstream: **26** across **17** projects.

<details>
<summary>Every upstream pull request, merged and open</summary>

#### Merged

**xlang-ai/OSWorld**

- [#994](https://github.com/xlang-ai/OSWorld/pull/994) fix(vscode): score JSONC settings in compare_config
- [#877](https://github.com/xlang-ai/OSWorld/pull/877) fix(slides): measure the unbulleted continuation line at marL + indent in a669ef01
- [#876](https://github.com/xlang-ai/OSWorld/pull/876) fix(gimp): ignore alpha when measuring a contrast increase
- [#687](https://github.com/xlang-ai/OSWorld/pull/687) fix(calc): read single absolute cells in conditional formatting formulas
- [#686](https://github.com/xlang-ai/OSWorld/pull/686) fix(gimp): only crop to visible content in check_image_size when ignore_transparent is set

**openenv/OpenEnv**

- [#1580](https://github.com/openenv/OpenEnv/pull/1580) Run coding_tools_env verification outside the notebook kernel
- [#1572](https://github.com/openenv/OpenEnv/pull/1572) fix(julia_env): match dangerous calls on a word boundary
- [#1570](https://github.com/openenv/OpenEnv/pull/1570) fix(tbench2_env): treat a nan or inf reward.txt as no verdict
- [#1569](https://github.com/openenv/OpenEnv/pull/1569) fix(finqa_env): strip the year label before the percentage points fallback

**artilai/connect**

- [#88](https://github.com/artilai/connect/pull/88) fix(server): list messages by an address with capitals
- [#86](https://github.com/artilai/connect/pull/86) fix(server): find an account by a name with capitals beyond ASCII

**comet-ml/opik**

- [#10587](https://github.com/comet-ml/opik/pull/10587) [issue-10586] [SDK] fix: keep BLEU weights when truncation leaves only zeros
- [#9503](https://github.com/comet-ml/opik/pull/9503) [issue-9502] [SDK] fix: keep an item's own id in evaluate_on_dict_items

**BerriAI/litellm**

- [#44230](https://github.com/BerriAI/litellm/pull/44230) fix(streaming): restore the token estimate for streams that send no usage

**EuroEval/EuroEval**

- [#2516](https://github.com/EuroEval/EuroEval/pull/2516) fix: keep LiteLLM scores aligned when a response has malformed logprobs

**Farama-Foundation/Gymnasium**

- [#1837](https://github.com/Farama-Foundation/Gymnasium/pull/1837) Fix `generate_random_map` hanging for `size=1` or `p=0`

**Farama-Foundation/MO-Gymnasium**

- [#206](https://github.com/Farama-Foundation/MO-Gymnasium/pull/206) Add the 18-step enemy-free tour to the resource-gathering Pareto front

**generalaction/emdash**

- [#3846](https://github.com/generalaction/emdash/pull/3846) fix(ssh): ignore trailing comments and negated Host patterns

**HKUDS/RAG-Anything**

- [#575](https://github.com/HKUDS/RAG-Anything/pull/575) fix(modalprocessors): don't cut regex fallback fields at escaped quotes

**mobile-next/mobile-mcp**

- [#627](https://github.com/mobile-next/mobile-mcp/pull/627) fix: let mobile_set_location set a latitude south of the equator

**mozilla-ai/any-llm**

- [#1832](https://github.com/mozilla-ai/any-llm/pull/1832) fix(openrouter): stop forwarding reasoning as a create() kwarg

**pipecat-ai/pipecat**

- [#7650](https://github.com/pipecat-ai/pipecat/pull/7650) Read "00:00" as "midnight", not "zero o'clock"

**preferencemodel/karotte**

- [#141](https://github.com/preferencemodel/karotte/pull/141) Anchor the RegexJudge examples to the end of the reply

**rhesis-ai/rhesis**

- [#3603](https://github.com/rhesis-ai/rhesis/pull/3603) fix(sdk): don't reuse a duplicated verdict for a skipped contract criterion

**stacklok/toolhive**

- [#7728](https://github.com/stacklok/toolhive/pull/7728) Sort env vars in k8s export output

**theopenco/llmgateway**

- [#5738](https://github.com/theopenco/llmgateway/pull/5738) fix(gateway): route Tencent streams as OpenAI

#### In review

Open ones are proposals until a maintainer merges them.

**NVIDIA-NeMo/Gym**

- [#5803](https://github.com/NVIDIA-NeMo/Gym/pull/5803) fix(string_match): strip units only when no letter is attached
- [#5802](https://github.com/NVIDIA-NeMo/Gym/pull/5802) fix(generative_reward_model): treat NaN or infinite scores as a parse failure
- [#5761](https://github.com/NVIDIA-NeMo/Gym/pull/5761) fix(codex_agent): record the model's cmd for exec_command calls
- [#5760](https://github.com/NVIDIA-NeMo/Gym/pull/5760) fix(trajectory): export cached input tokens from the live transcript
- [#5733](https://github.com/NVIDIA-NeMo/Gym/pull/5733) feat(harbor): let a dataset name the reward.json key that is the score

**xlang-ai/OSWorld**

- [#1013](https://github.com/xlang-ai/OSWorld/pull/1013) fix(gimp): compare color and alpha in compare_image_list
- [#1012](https://github.com/xlang-ai/OSWorld/pull/1012) fix(chrome): accept only Manchester, GB in 368d9ba4
- [#1011](https://github.com/xlang-ai/OSWorld/pull/1011) fix(slides): apply the split run fix to compare_pptx_files_robust
- [#1005](https://github.com/xlang-ai/OSWorld/pull/1005) fix(calc): read cells and sparklines from the named sheet (#565 subset)
- [#1004](https://github.com/xlang-ai/OSWorld/pull/1004) fix(multi_apps): fail 2b9493d7 while LibreOffice is still running

**mozilla-ai/any-llm**

- [#1851](https://github.com/mozilla-ai/any-llm/pull/1851) fix(cohere): give every chunk of a stream the message-start id
- [#1850](https://github.com/mozilla-ai/any-llm/pull/1850) fix(gemini): reuse one id for every chunk of a stream
- [#1849](https://github.com/mozilla-ai/any-llm/pull/1849) fix(anthropic): reuse the message id for every chunk of a stream

**OpenAdaptAI/openadapt-evals**

- [#371](https://github.com/OpenAdaptAI/openadapt-evals/pull/371) fix: score WAA tasks that declare no expected in evaluate_server.py
- [#370](https://github.com/OpenAdaptAI/openadapt-evals/pull/370) fix: run postconfig execute and launch steps in evaluate_server.py
- [#369](https://github.com/OpenAdaptAI/openadapt-evals/pull/369) fix: pass evaluator options to WAA metrics in evaluate_server.py

**openenv/OpenEnv**

- [#1920](https://github.com/openenv/OpenEnv/pull/1920) fix(envs): read reward, done and metadata from the step envelope
- [#1917](https://github.com/openenv/OpenEnv/pull/1917) fix(cli): make the push base image work on multi-stage Dockerfiles
- [#1896](https://github.com/openenv/OpenEnv/pull/1896) fix(repl_env): run the code on the last allowed step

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

**0sec-labs/0security**

- [#1645](https://github.com/0sec-labs/0security/pull/1645) fix(bench): keep a saved result when the spend cap skips a scan

**abhigyanpatwari/GitNexus**

- [#4768](https://github.com/abhigyanpatwari/GitNexus/pull/4768) fix(eval): write summary.json as a file when no instances are selected

**ag2ai/ag2**

- [#3914](https://github.com/ag2ai/ag2/pull/3914) fix(tealtiger): reserve the call cost before the rate-limit wait

**AgnostAI/support-desk-bench**

- [#1](https://github.com/AgnostAI/support-desk-bench/pull/1) Make `bench.py report` intervals independent of file listing order

**allenai/open-instruct**

- [#2212](https://github.com/allenai/open-instruct/pull/2212) Fix ReSearchVerifierF1 format check for responses with one finish tag

**allenai/reward-bench**

- [#314](https://github.com/allenai/reward-bench/pull/314) Prometheus judge: "[RESULT] A." or "[RESULT] (A)" is scored as an error (`process_judgement` reads the last character)

**alpic-ai/skybridge**

- [#1183](https://github.com/alpic-ai/skybridge/pull/1183) fix(core): try RFC 8414 path-insertion URLs in OAuth discovery

**apache/burr**

- [#1113](https://github.com/apache/burr/pull/1113) fix(core): use format kwarg in visualize when the path has no suffix

**ArcadeAI/arcade-mcp**

- [#1096](https://github.com/ArcadeAI/arcade-mcp/pull/1096) fix(arcade-tdk): read Graph Retry-After from APIError.response_headers

**areal-project/AReaL**

- [#2209](https://github.com/areal-project/AReaL/pull/2209) fix(reward): compare CLEVR counts by value, not by string

**Arize-ai/openinference**

- [#4861](https://github.com/Arize-ai/openinference/pull/4861) fix(openllmetry): read token counts from OpenLLMetry 0.55+ usage keys

**Arize-ai/phoenix**

- [#19007](https://github.com/Arize-ai/phoenix/pull/19007) fix(evals-ts): reject a non-finite beta in the precision, recall and F-score evaluators

**assafelovic/gpt-researcher**

- [#2586](https://github.com/assafelovic/gpt-researcher/pull/2586) fix(multi-agent): use md2pdf 2.x keywords and require md2pdf>=5.0.0

**bespokelabsai/AutoResearchExam**

- [#24](https://github.com/bespokelabsai/AutoResearchExam/pull/24) FastAdv: normalize logit scale in both directions

**BetterDB-inc/monitor**

- [#883](https://github.com/BetterDB-inc/monitor/pull/883) Use approved per-category thresholds in cache threshold recommendations

**brekkylab/backlot**

- [#2114](https://github.com/brekkylab/backlot/pull/2114) gmail: a long run of digits and a unit in a larger:, smaller: or size: value is read as a shorter size is

**browser-use/rl-env-use**

- [#9](https://github.com/browser-use/rl-env-use/pull/9) grounded: count only the source's own repo on shared hosts, and skip pages that echo the answer from their URL

**collinear-ai/yc-bench**

- [#48](https://github.com/collinear-ai/yc-bench/pull/48) fix: start each episode with a fresh conversation in multi-episode runs

**comet-ml/opik**

- [#10721](https://github.com/comet-ml/opik/pull/10721) [issue-10720] [SDK] fix: keep other feedback scores when one is NaN or infinite

**confident-ai/deepeval**

- [#4258](https://github.com/confident-ai/deepeval/pull/4258) fix(evaluate): report span results as passed when their metrics pass

**dynamiq-ai/dynamiq**

- [#1264](https://github.com/dynamiq-ai/dynamiq/pull/1264) fix(validators): reject NaN and Infinity in ValidJSON

**e2b-dev/E2B**

- [#2313](https://github.com/e2b-dev/E2B/pull/2313) fix(sdk): match long process names in waitForProcess and wait_for_process

**Eigenwise/atomic-agents**

- [#538](https://github.com/Eigenwise/atomic-agents/pull/538) fix(wikipedia): report failed queries instead of empty results

**EleutherAI/lm-evaluation-harness**

- [#4934](https://github.com/EleutherAI/lm-evaluation-harness/pull/4934) fix(aime): accept zero-padded integer answers

**facebookresearch/meta-agents-research-environments**

- [#151](https://github.com/facebookresearch/meta-agents-research-environments/pull/151) Treat a missing and an empty phone number as equal in phone_number_checker

**Farama-Foundation/Gymnasium**

- [#1959](https://github.com/Farama-Foundation/Gymnasium/pull/1959) Fix `FuncEnv.transform` not transforming `transition_info`

**Farama-Foundation/Minigrid**

- [#622](https://github.com/Farama-Foundation/Minigrid/pull/622) Stop placing the FourRooms agent on a fixed goal

**Farama-Foundation/PettingZoo**

- [#1627](https://github.com/Farama-Foundation/PettingZoo/pull/1627) Fix bombardment_test crash on dict observations with action masks

**Farama-Foundation/Shimmy**

- [#195](https://github.com/Farama-Foundation/Shimmy/pull/195) Stop OpenSpiel dead steps from adding the final rewards again

**feyninc/tokie**

- [#39](https://github.com/feyninc/tokie/pull/39) bug(tokie): apply a template nested in a sequence post-processor

**future-agi/traceAI**

- [#955](https://github.com/future-agi/traceAI/pull/955) fix(fi-instrumentation-otel): strip trailing slash from FI_BASE_URL in eval requests

**Giskard-AI/giskard-oss**

- [#3104](https://github.com/Giskard-AI/giskard-oss/pull/3104) fix(checks): case-fold text in StringMatching when case_sensitive=False

**gotempsh/temps**

- [#2688](https://github.com/gotempsh/temps/pull/2688) docs(cli): document every command group in the generated CLI reference

**Halluminate/westworld**

- [#7](https://github.com/Halluminate/westworld/pull/7) fix: drop the leading zero from days in task statement dates

**harbor-framework/harbor**

- [#4160](https://github.com/harbor-framework/harbor/pull/4160) fix(rewardkit): score unreadable CSV and xlsx files instead of aborting

**HarnessRouter/harnessrouter**

- [#997](https://github.com/HarnessRouter/harnessrouter/pull/997) A wait the provider names in minutes and seconds (7m12s) is passed on

**HelixDB/helix-db**

- [#1488](https://github.com/HelixDB/helix-db/pull/1488) fix(python-sdk): raise a Network error for a truncated sync response

**HKUDS/RAG-Anything**

- [#591](https://github.com/HKUDS/RAG-Anything/pull/591) fix(modalprocessors): parse replies with line breaks inside JSON strings

**InterfazeAI/interfaze-python**

- [#28](https://github.com/InterfazeAI/interfaze-python/pull/28) fix: add the text property to AsyncInterfazeStream

**JudgmentLabs/judgeval**

- [#837](https://github.com/JudgmentLabs/judgeval/pull/837) fix(evaluation): page through run results and match them to examples by id

**katanemo/plano**

- [#1079](https://github.com/katanemo/plano/pull/1079) fix(cli): read DO cached-read price keys in planoai obs pricing

**kernel/kernel-images**

- [#561](https://github.com/kernel/kernel-images/pull/561) Capture bodies for problem+json and other +json/+xml responses

**laminar-run/dealer-desk**

- [#7](https://github.com/laminar-run/dealer-desk/pull/7) Keep new repair order and deal numbers unique after a delete

**latitude-dev/latitude-llm**

- [#4996](https://github.com/latitude-dev/latitude-llm/pull/4996) fix(spans): read Vercel AI SDK ai.usage.reasoningTokens

**Leeroo-AI/kapso**

- [#258](https://github.com/Leeroo-AI/kapso/pull/258) fix(report): an unverified or unjudged attempt is never the deliverable

**letterstory/letter**

- [#73](https://github.com/letterstory/letter/pull/73) fix(crawl): code blocks keep their indentation

**livekit/agents**

- [#8420](https://github.com/livekit/agents/pull/8420) fix(evals): count errored judges as not passed in JudgeGroup

**maingen/sample-sb-002**

- [#1](https://github.com/maingen/sample-sb-002/pull/1) Leave cost_estimate_usd out of the report when it is not filed

**manaflow-ai/cmux**

- [#88015](https://github.com/manaflow-ai/cmux/pull/88015) Stop showing ssh-tmux Claude panes as Running after an API error

**microsoft/agent-lightning**

- [#734](https://github.com/microsoft/agent-lightning/pull/734) fix(examples): parse thousands separators in the Calc-X reward

**Mirascope/mirascope**

- [#3125](https://github.com/Mirascope/mirascope/pull/3125) fix(llm): keep tool calls that start inside the format tool in streams()

**omnara-ai/omnara**

- [#1088](https://github.com/omnara-ai/omnara/pull/1088) fix(web): carry rounded seconds into minutes in trace durations

**open-compass/VLMEvalKit**

- [#2009](https://github.com/open-compass/VLMEvalKit/pull/2009) fix(mmlongbench-doc): compute overall F1 as the official eval does

**openlit/openlit**

- [#2351](https://github.com/openlit/openlit/pull/2351) fix(python-sdk): remove LangChain wrappers on uninstrument

**oumi-ai/oumi**

- [#2849](https://github.com/oumi-ai/oumi/pull/2849) fix(inference): send a list system message to Anthropic as text blocks

**plurai-ai/plurai-plugins**

- [#15](https://github.com/plurai-ai/plurai-plugins/pull/15) Fix ask_user being refused after a rejected Optimize message

**PostHog/posthog-python**

- [#1446](https://github.com/PostHog/posthog-python/pull/1446) fix(ai): keep caller token counts on streamed generations

**preferencemodel/karotte**

- [#216](https://github.com/preferencemodel/karotte/pull/216) Keep the run going when a bash call's arguments are not a JSON object

**promptfoo/promptfoo**

- [#13431](https://github.com/promptfoo/promptfoo/pull/13431) fix(matchers): fall back to the verdict for non-numeric rubric scores

**punkpeye/fastmcp**

- [#740](https://github.com/punkpeye/fastmcp/pull/740) fix: log ping failures as errors for critical, alert and emergency levels

**pydantic/genai-prices**

- [#1104](https://github.com/pydantic/genai-prices/pull/1104) Price deepseek-chat and deepseek-reasoner after DeepSeek ended off-peak pricing

**rhesis-ai/rhesis**

- [#3614](https://github.com/rhesis-ai/rhesis/pull/3614) fix(sdk): match verdicts that echo the prompt label or add a period

**SalesforceAIResearch/CRMArena**

- [#32](https://github.com/SalesforceAIResearch/CRMArena/pull/32) fix(evaluator): import re for the judge reply fallback parser

**sourcebot-dev/sourcebot-helm-chart**

- [#165](https://github.com/sourcebot-dev/sourcebot-helm-chart/pull/165) fix: use the subchart Service names for bundled PostgreSQL and Redis hosts

**spacesheep-dev/sessionpipe**

- [#415](https://github.com/spacesheep-dev/sessionpipe/pull/415) codex: a session's repo is spelled the way git's facts spell it

**superloglabs/photon**

- [#3](https://github.com/superloglabs/photon/pull/3) Decode stdin with surrogateescape like log files in detect

**superserve-ai/superserve**

- [#766](https://github.com/superserve-ai/superserve/pull/766) fix(python-sdk): parse any fractional-second length on Python 3.9 and 3.10

**synth-laboratories/containers**

- [#73](https://github.com/synth-laboratories/containers/pull/73) fix(gold): report a crashed rollout's reward as absent, not 0.0

**TerseAI/durable-actors**

- [#760](https://github.com/TerseAI/durable-actors/pull/760) Build Python actors declared with one or two type arguments

**thinking-machines-lab/tinker-cookbook**

- [#994](https://github.com/thinking-machines-lab/tinker-cookbook/pull/994) fix(eval): shuffle GPQA choices so the answer is not always A

**ThousandBirdsInc/chidori**

- [#207](https://github.com/ThousandBirdsInc/chidori/pull/207) sdk/python: get_checkpoint returns the session's input instead of {}

**traccia-ai/traccia-py**

- [#133](https://github.com/traccia-ai/traccia-py/pull/133) fix(rate-limiter): stop blocking on spans that will be dropped anyway

**traceloop/openllmetry**

- [#4985](https://github.com/traceloop/openllmetry/pull/4985) fix(litellm): record image URLs passed as a plain string

**vespa-engine/pyvespa**

- [#1450](https://github.com/vespa-engine/pyvespa/pull/1450) fix: write query_profile_config files in the Vespa Cloud zip

**VRSEN/agency-swarm**

- [#900](https://github.com/VRSEN/agency-swarm/pull/900) fix(tools): apply OpenAPI path-level parameters to each operation

<sub>Updated daily from the GitHub search API by <code>scripts/upstream.py</code>.</sub>

</details>
<!-- UPSTREAM:END -->

**What I work with**

Python, TypeScript, React, Node, Express, MongoDB, Django, FastAPI, PostgreSQL, LangGraph, ChromaDB, PyTorch, Spark, Docker, GitHub Actions.

<br>

zuraizwork@gmail.com

<sub>If you're building an LLM product, an agent or an eval and want someone who checks that a pass means what it should, I'd like to hear about it.</sub>
