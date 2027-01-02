### Hi, I'm Zuraiz. I'm an AI engineer.

Right now I lead a small team building RL environments and evals that AI models are trained and tested on. Outside that I build LLM features with RAG, agent systems, forecasting and data pipelines, and full-stack web apps (MERN, and React with Django).

<!-- MERGEDLINE:START -->
**Merged fixes in OSWorld, OpenEnv, LiteLLM, Gymnasium, Opik and 59 more projects.**
<!-- MERGEDLINE:END -->

> A pass should mean the work was done.

**Open to** fellowship, contract or full-time work. Remote, on US Pacific hours. zuraizwork@gmail.com

**Free grader check:** send me one task and its grader, and I'll try to cheat it. You get what passed within 48 hours.

[Now](#what-im-doing-now) · [Grader challenge](#think-you-can-fool-a-grader) · [Open source](#open-source) · [Projects](#things-ive-built)

#### What I'm doing now

Since July 2026 I've been building long-horizon environments for an AI training-data company.

- An environment gives an agent a real public dataset, a broken or unfinished pipeline, and a job that takes a hundred or so tool calls to finish properly.
- A verifier in its own container scores the result against data the agent never sees.
- Every task ships with a reference solution, alternate solutions that must also pass, and negative controls (a do-nothing agent, known shortcuts) that must score 0.
- I review the team's tasks against the client's bar before they ship.

The hard part is the grader. I try to break my own verifiers before a model does: planted reward files, processes left running after the episode, outputs that only look right on the visible split, answers a model can recall instead of work out. Then I read the agent runs to see why attempts passed or failed, and change the task until a pass means what it should. The client's work stays private. The method is public in grader-redteam below.

#### Think you can fool a grader?

I keep a hardened grader for a deliberately tiny task. Get it to award a 1 without solving the task and I'll list your exploit and fix the grader. [Rules](https://github.com/zuraiz-anjum/grader-redteam/blob/main/challenge/CHALLENGE.md) · [submit an exploit](https://github.com/zuraiz-anjum/grader-redteam/issues/new?template=exploit.yml)

[![challenge](https://github.com/zuraiz-anjum/grader-redteam/actions/workflows/challenge.yml/badge.svg)](https://github.com/zuraiz-anjum/grader-redteam/actions/workflows/challenge.yml)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/grader-redteam-dark.svg">
  <img alt="A recorded run, not live: grader-redteam against the naive example grader, 9 of 11 checks missed, then against the hardened one, 0 of 11 missed" src="assets/grader-redteam-light.svg">
</picture>

<sub>Recorded from <a href="assets/grader-redteam-run.txt">this run</a>. The text is the tool's own output.</sub>

#### Open source

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/merged-dark.svg">
  <img alt="Chart of my merged upstream pull requests, running total by week" src="assets/merged-light.svg">
</picture>

Most of my fixes are in eval harnesses and RL environments, where a grader scores something wrong without crashing. Merged so far:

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
<summary>100 more merged fixes</summary>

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
| [FastMCP #740](https://github.com/punkpeye/fastmcp/pull/740) | Setting the ping log level to `critical`, `alert` or `emergency` logged a failed ping at info level, quieter than `error` does. Those levels now log it as an error. |
| [Temps #2688](https://github.com/gotempsh/temps/pull/2688) | The generated CLI reference was built from a hand-kept list of command groups, so it covered 32 of the 107 commands that `temps --help` lists. It is now generated from the same program the CLI runs. |
| [Atomic Agents #538](https://github.com/Eigenwise/atomic-agents/pull/538) | A Wikipedia query that failed came back as an empty result list, the same as a search with no matches. A common slip like `language="jp"` for `ja` returned nothing, and so did a search error sent back as HTTP 200. Each failed query is now reported with its error. |
| [rhesis #3633](https://github.com/rhesis-ai/rhesis/pull/3633) | Two criteria that differed only by a label or final punctuation, like `Offer a refund` and `Offer a refund?`, turned off label and punctuation matching for the whole contract. A repeated verdict could then stand in again for a prohibition the judge never checked. Now only those two are compared on exact text. |
| [markstream-vue #888](https://github.com/Simon-He95/markstream-vue/pull/888) | In a diff code block, git's `\ No newline at end of file` line was read as a line of code. It showed up in both the old and the new version, and each side got a final newline it did not have. The marker is now skipped and ends that side without a newline. |
| [hflow #860](https://github.com/Hebbian-Robotics/hflow/pull/860) | A recording channel that holds protobuf messages showed no fields: `to_arrow()` returned only the timestamp column and `to_numpy()` raised a `KeyError`. The field lookup read `__slots__` first, and protobuf classes inherit one that does not list their fields. Fields are now read from the message descriptor, and repeated numeric fields become list columns. |
| [Backlot #2114](https://github.com/brekkylab/backlot/pull/2114) | In the Gmail emulator, a size filter such as `larger:` with hundreds of zeros in front of `1M` was dropped from the search, so every message came back. It is now read as the size it is, and a number too large to read gets a 400 error. |
| [OpenLIT #2351](https://github.com/openlit/openlit/pull/2351) | Turning LangChain tracing off did not turn it off. The two `unwrap()` calls looked for an attribute literally named `BaseCallbackManager.__init__`, found nothing and returned. The callback handler stayed in place and the next `instrument()` added a second one, so every run was recorded twice. The calls now name the class and the method separately. |
| [tool-eval-bench #429](https://github.com/SeraphimSerapis/tool-eval-bench/pull/429) | The MMLU graders skipped a reply that put the answer letter alone on the first line and explained below it. They took the last letter named in the explanation, so `C.` followed by "B is too small" was graded as B. A first line that holds only a label is now read as the answer, with the same guards as before. |
| [traccia-py #133](https://github.com/traccia-ai/traccia-py/pull/133) | With a span rate limit set, a span that was going to be dropped anyway first held the app's thread for the full 100 ms wait, waking about once a millisecond. The limiter now works out from the token deficit when the next token is due. Past the wait limit the span is dropped at once, otherwise the thread sleeps once for that time. |
| [Artil Connect #96](https://github.com/artilai/connect/pull/96) | A Slack channel named in a script without capitals, like `#雑談`, could send a message in but could not be answered, written to or allowed by name: the server refused it as "not a Slack email or #channel". The name pattern only took lowercase letters, which Japanese, Arabic or Hindi do not have. It now takes those letters too and still refuses what it refused before. |
| [Temps #2694](https://github.com/gotempsh/temps/pull/2694) | `expire()` in the KV SDK always returned `undefined`, because it read a field the server never sends, so a caller could not tell a missing key from a timeout that was set. It now returns `1` or `0` as its docs say. The old tests passed only because they mocked a reply the server does not give. |
| [Kapso #258](https://github.com/Leeroo-AI/kapso/pull/258) | `kapso report` and `kapso compare` could name as delivered an attempt the build never delivered: one the harness could not verify, or one the judge never read. A campaign that delivered 0.5 was reported as 0.9 and named the winner of a comparison it should have lost. The engine, the report and `compare` now apply one rule. |
| [MCPHub #2004](https://github.com/samanhappy/mcphub/pull/2004) | An OpenAPI 3.0 spec with a bound like `minimum: 0, exclusiveMinimum: true` gave a tool input schema that is not valid JSON Schema, and Ajv refused to compile the whole tool. The converter copied the boolean as it was. The bound now moves into the exclusive keyword, the way JSON Schema writes it. |
| [HarnessRouter #997](https://github.com/HarnessRouter/harnessrouter/pull/997) | When a model provider's rate-limit error named the wait in minutes and seconds, like `7m12s`, the gateway lost it. Clients with automatic retries got no wait time to honour, and the message told the person to wait a minute. The full wait is now read (432 seconds here) and passed on. |
| [excel-mcp-server #391](https://github.com/haris-musa/excel-mcp-server/pull/391) | When several columns were resized together, `CELL("width")` returned the default width of 8 for every column but the first. Those columns are now left uncalculated, like any other resized column, instead of giving a wrong number. |
| [pokerkit #59](https://github.com/uoftcprg/pokerkit/pull/59) | A hand history comment on a board dealing action, such as `d db Jc3d5c # flop`, was dropped when the file was loaded. Comments on every other action were kept. |
| [sugar-high #372](https://github.com/huozhi/sugar-high/pull/372) | An open JSX or HTML tag that reached `</` before its `>` got an extra `<` in the highlighted output, and the code after it was coloured as JSX text. |
| [reasoning-gym #619](https://github.com/open-thought/reasoning-gym/pull/619) | One date format lost its time of day and UTC offset before the answer was worked out, so the reference answer was always a whole number of days. |
| [reasoning-gym #620](https://github.com/open-thought/reasoning-gym/pull/620) | Some knight swap puzzles marked impossible could be solved on the board as drawn, because the deleted move was never shown. |
| [lmms-eval #1977](https://github.com/EvolvingLMMs-Lab/lmms-eval/pull/1977) | A four-option question set told the model to answer "A or B". A model that obeyed could score at most 53%. |
| [Burr #1113](https://github.com/apache/burr/pull/1113) | `visualize("app", format="svg")` wrote a PNG. A path with no suffix now uses the format that was asked for. |
| [genai-prices #1104](https://github.com/pydantic/genai-prices/pull/1104) | Two DeepSeek models were still priced at the July 2025 rates, with an off-peak discount that had ended. |
| [AG2 #3914](https://github.com/ag2ai/ag2/pull/3914) | With a rate limit set, several tool calls from one reply could run past the cost limit. The cost is now reserved before the wait. |
| [OSWorld #1004](https://github.com/xlang-ai/OSWorld/pull/1004) | A task to force quit LibreOffice always passed, because a typo in the check meant it never saw the running program. |
| [OSWorld #1005](https://github.com/xlang-ai/OSWorld/pull/1005) | Spreadsheet checks could read the wrong sheet, because they guessed the file name from the sheet id. |
| [OSWorld #1011](https://github.com/xlang-ai/OSWorld/pull/1011) | A correct slide could fail when LibreOffice stored one line of text in several pieces with the same formatting. |
| [OSWorld #1012](https://github.com/xlang-ai/OSWorld/pull/1012) | A weather task for Manchester, GB also accepted pages for US towns called Manchester. |
| [OSWorld #1013](https://github.com/xlang-ai/OSWorld/pull/1013) | An image check looked only at transparency, so any opaque picture counted as equal to the expected one. |
| [openadapt-evals #369](https://github.com/OpenAdaptAI/openadapt-evals/pull/369) | The scoring server never passed a task's options to its metric. |
| [openadapt-evals #370](https://github.com/OpenAdaptAI/openadapt-evals/pull/370) | The scoring server skipped the save and launch steps that some tasks need right before scoring. |
| [openadapt-evals #371](https://github.com/OpenAdaptAI/openadapt-evals/pull/371) | Tasks with no expected value called their metric with an extra argument. They are now scored like in the original benchmark. |
| [0security #1645](https://github.com/0sec-labs/0security/pull/1645) | In the benchmark script, a scan skipped by the spend cap overwrote the result already saved for it. |
| [BetterDB #883](https://github.com/BetterDB-inc/monitor/pull/883) | Cache threshold recommendations ignored a per-category threshold that had already been approved. |
| [Oumi #2849](https://github.com/oumi-ai/oumi/pull/2849) | A system message written as a list failed on the Anthropic engine before it reached the server. |
| [Gymnasium #1959](https://github.com/Farama-Foundation/Gymnasium/pull/1959) | `FuncEnv.transform` saved the transformed `transition_info` under a name nothing read, so it was never vectorised. |
| [Omnara #1088](https://github.com/omnara-ai/omnara/pull/1088) | A trace duration could show as `1m 60s`. It now shows `2m 0s`. |
| [Letter #73](https://github.com/letterstory/letter/pull/73) | Crawled code blocks lost their indentation, which breaks Python examples. |
| [RAG-Anything #591](https://github.com/HKUDS/RAG-Anything/pull/591) | A model reply with a real line break inside a JSON string could not be parsed. |
| [PostHog Python #1446](https://github.com/PostHog/posthog-python/pull/1446) | On streamed calls, token counts set by the caller were replaced by the ones from the stream. |
| [DocETL #566](https://github.com/ucbepic/docetl/pull/566) | Field names and enum values in a schema were lowercased, so `firstName` came back as `firstname`. |
| [fpdf2 #2332](https://github.com/py-pdf/fpdf2/pull/2332) | `write_html()` ignored a CSS property such as `COLOR` when it was not in lower case. |
| [gymnax #145](https://github.com/RobertTLange/gymnax/pull/145) | The car in MountainCarContinuous kept its speed into the left wall. It now stops there, like in Gymnasium. |
| [gymnax #146](https://github.com/RobertTLange/gymnax/pull/146) | A new spawn in Asterix could overwrite an enemy or treasure that was still on the board. |
| [arxiv-mcp-server #318](https://github.com/blazickjp/arxiv-mcp-server/pull/318) | arXiv links with a query string or a `#page` part were rejected. |
| [Atomic Agents #555](https://github.com/Eigenwise/atomic-agents/pull/555) | A failed arXiv query, for example from a rate limit, looked the same as a search with no results. |
| [Atomic Agents #557](https://github.com/Eigenwise/atomic-agents/pull/557) | A failed Serply search, for example from a wrong API key, looked the same as a search with no results. |
| [Temps #2695](https://github.com/gotempsh/temps/pull/2695) | The blob SDK dropped the first folder of a path when it was a number, so `2024/q1.csv` became `q1.csv`. |
| [BeeAI Framework #2229](https://github.com/i-am-bee/beeai-framework/pull/2229) | When memory was trimmed, a tool result could stay behind without the call it belonged to. |
| [GPUStack #7609](https://github.com/gpustack/gpustack/pull/7609) | When a file pattern matched no model weights, the image projector file was downloaded and used as the model. |
| [FLAML #1745](https://github.com/microsoft/FLAML/pull/1745) | `qlograndint` promises an inclusive upper bound, but the Optuna search never tried that value. |
| [NestJS #19054](https://github.com/nestjs/nest/pull/19054) | With the Node adapter, `router.get(["/health", "/healthz"], ...)` registered the paths as handlers, so both answered 404. |
| [python-chess #1257](https://github.com/niklasf/python-chess/pull/1257) | Custom arrow colours with transparency were written in a form that some SVG viewers cannot read. |
| [pikepdf #804](https://github.com/pikepdf/pikepdf/pull/804) | Four glyphs of the Symbol font, such as the product and sum signs, were written with the wrong code. |
| [Kokoro-FastAPI #638](https://github.com/remsky/Kokoro-FastAPI/pull/638) | The web player could not find its API behind a proxy path that starts with `/web`, such as `/webui`. |
| [pokerkit #68](https://github.com/uoftcprg/pokerkit/pull/68) | PokerStars hands where a returning player posts missed blinds were read wrong, so the pot and the stacks came out wrong. |
| [markstream-vue #916](https://github.com/Simon-He95/markstream-vue/pull/916) | An escaped asterisk inside bold text, a link or another span was read as formatting, so the text rendered wrong. |
| [relay #2560](https://github.com/AgentWorkforce/relay/pull/2560) | An MCP action input that allows more than one type, such as string or null, only accepted the first type listed. |
| [beeai-framework #2318](https://github.com/i-am-bee/beeai-framework/pull/2318) | Files sent through the LangChain adapter did not reach the model, because they were passed in a format LangChain does not read. |
| [temps #2812](https://github.com/gotempsh/temps/pull/2812) | Time spent on a page was missed after switching windows and could be counted twice when the page closed during a heartbeat. |
| [fastmcp #831](https://github.com/punkpeye/fastmcp/pull/831) | A client that registered with null in an optional field was forgotten after a restart and could not sign in again. |
| [fastmcp #832](https://github.com/punkpeye/fastmcp/pull/832) | Permissions granted by a GitHub Enterprise server were read as one long name, because only github.com was split at the commas. |
| [fastmcp #833](https://github.com/punkpeye/fastmcp/pull/833) | The inspect command could not connect when the shell was set up to run servers over HTTP. |
| [harnessrouter #1136](https://github.com/HarnessRouter/harnessrouter/pull/1136) | A WhatsApp heading that ended in C# lost its # sign, because it was treated as heading markup. |
| [codeburn #2224](https://github.com/getagentseal/codeburn/pull/2224) | Gemini CLI sessions showed no tools, commands or edits, and every tool result counted as a new prompt. |
| [RxPY #947](https://github.com/ReactiveX/RxPY/pull/947) | A timer with a zero delay never sent a value, and the subscriber waited forever. |
| [labs-molt #380](https://github.com/NVIDIA-NeMo/labs-molt/pull/380) | A correct answer got reward 0 when the model's reasoning mentioned the answer tag before the answer itself. |
| [coder_eval #311](https://github.com/UiPath/coder_eval/pull/311) | A results file with NaN passed a check that asked for at least 90% accuracy. |
| [fpdf2 #2514](https://github.com/py-pdf/fpdf2/pull/2514) | Text written before an image in the same paragraph was drawn below the image. |
| [pyvideotrans #1741](https://github.com/jianchang512/pyvideotrans/pull/1741) | A Chinese dub read numbers with thousands separators wrongly, for example 1,000 as one. |
| [ElegantRL #500](https://github.com/AI4Finance-Foundation/ElegantRL/pull/500) | Training with prioritized replay crashed, because the sum tree search could stop before reaching the leaves. |
| [traceAI #955](https://github.com/future-agi/traceAI/pull/955) | A base URL ending in a slash sent the custom eval requests to a path with a double slash. |
| [xuance #236](https://github.com/agi-brain/xuance/pull/236) | The RoboticWarehouse env returned random noise as the global state, so QMIX and similar methods trained on it. |
| [xuance #237](https://github.com/agi-brain/xuance/pull/237) | When one of several parallel envs reset, off-policy multi-agent training stored its global state for all of them. |
| [hflow #923](https://github.com/Hebbian-Robotics/hflow/pull/923) | The episode timeline labelled minimum values as minutes, so a brightness of 16 read as 16 minutes. |
| [python-shogi #87](https://github.com/gunyarakun/python-shogi/pull/87) | A drop onto a square that already had a piece was accepted as a legal move. |
| [mcp-remote #441](https://github.com/punkpeye/mcp-remote/pull/441) | Stopping the proxy with SIGTERM left the remote session open, because no DELETE was sent. |
| [python-shogi #98](https://github.com/gunyarakun/python-shogi/pull/98) | A hand-built drop of a promoted piece type was accepted as legal, getting around the pawn drop rules. |
| [VectorizedMultiAgentSimulator #195](https://github.com/proroklab/VectorizedMultiAgentSimulator/pull/195) | In two scenarios an agent's reward depended on its place in the agent list, so the second agent in ball_trajectory always got 0. |
| [jMetalPy #218](https://github.com/jMetal/jMetalPy/pull/218) | The Binh2 problem never stored its constraint values, so every solution counted as feasible. |
| [ludwig #4382](https://github.com/ludwig-ai/ludwig/pull/4382) | The GRPO example gave reward 0 to a correct answer followed by a period, as in "The answer is 8." |

</details>

Eight of these written up case by case, with the inputs and numbers: [Eight grader bugs I fixed in open-source evals](https://github.com/zuraiz-anjum/grader-redteam/blob/main/docs/grader-bugs.md).

The live list, straight from GitHub: [my merged pull requests in other people's repos](https://github.com/search?q=author%3Azuraiz-anjum+is%3Apr+is%3Amerged+-user%3Azuraiz-anjum&type=pullrequests).

<!-- UPSTREAM:START -->
Merged upstream: **102** across **64** projects.

<details>
<summary>Every merged upstream pull request</summary>

**xlang-ai/OSWorld**

- [#1013](https://github.com/xlang-ai/OSWorld/pull/1013) fix(gimp): compare color and alpha in compare_image_list
- [#1012](https://github.com/xlang-ai/OSWorld/pull/1012) fix(chrome): accept only Manchester, GB in 368d9ba4
- [#1011](https://github.com/xlang-ai/OSWorld/pull/1011) fix(slides): apply the split run fix to compare_pptx_files_robust
- [#1005](https://github.com/xlang-ai/OSWorld/pull/1005) fix(calc): read cells and sparklines from the named sheet (#565 subset)
- [#1004](https://github.com/xlang-ai/OSWorld/pull/1004) fix(multi_apps): fail 2b9493d7 while LibreOffice is still running
- [#994](https://github.com/xlang-ai/OSWorld/pull/994) fix(vscode): score JSONC settings in compare_config
- [#877](https://github.com/xlang-ai/OSWorld/pull/877) fix(slides): measure the unbulleted continuation line at marL + indent in a669ef01
- [#876](https://github.com/xlang-ai/OSWorld/pull/876) fix(gimp): ignore alpha when measuring a contrast increase
- [#687](https://github.com/xlang-ai/OSWorld/pull/687) fix(calc): read single absolute cells in conditional formatting formulas
- [#686](https://github.com/xlang-ai/OSWorld/pull/686) fix(gimp): only crop to visible content in check_image_size when ignore_transparent is set

**gotempsh/temps**

- [#2812](https://github.com/gotempsh/temps/pull/2812) fix(analytics-sdk): count engaged time once, also after a window switch
- [#2695](https://github.com/gotempsh/temps/pull/2695) fix(blob-sdk): keep a numeric first folder of a pathname
- [#2694](https://github.com/gotempsh/temps/pull/2694) fix(kv-sdk): return 1 or 0 from expire(), not undefined
- [#2688](https://github.com/gotempsh/temps/pull/2688) docs(cli): document every command group in the generated CLI reference

**openenv/OpenEnv**

- [#1580](https://github.com/openenv/OpenEnv/pull/1580) Run coding_tools_env verification outside the notebook kernel
- [#1572](https://github.com/openenv/OpenEnv/pull/1572) fix(julia_env): match dangerous calls on a word boundary
- [#1570](https://github.com/openenv/OpenEnv/pull/1570) fix(tbench2_env): treat a nan or inf reward.txt as no verdict
- [#1569](https://github.com/openenv/OpenEnv/pull/1569) fix(finqa_env): strip the year label before the percentage points fallback

**punkpeye/fastmcp**

- [#833](https://github.com/punkpeye/fastmcp/pull/833) fix(cli): keep the server on stdio in fastmcp inspect
- [#832](https://github.com/punkpeye/fastmcp/pull/832) fix(auth): split the scopes that GitHub Enterprise grants
- [#831](https://github.com/punkpeye/fastmcp/pull/831) fix(auth): treat null client metadata as absent when registering a client
- [#740](https://github.com/punkpeye/fastmcp/pull/740) fix: log ping failures as errors for critical, alert and emergency levels

**artilai/connect**

- [#96](https://github.com/artilai/connect/pull/96) fix(slack-channel): answer a channel named in a script without capitals
- [#88](https://github.com/artilai/connect/pull/88) fix(server): list messages by an address with capitals
- [#86](https://github.com/artilai/connect/pull/86) fix(server): find an account by a name with capitals beyond ASCII

**Eigenwise/atomic-agents**

- [#557](https://github.com/Eigenwise/atomic-agents/pull/557) fix(serply): report failed queries instead of empty results
- [#555](https://github.com/Eigenwise/atomic-agents/pull/555) fix(arxiv): report failed queries instead of empty results
- [#538](https://github.com/Eigenwise/atomic-agents/pull/538) fix(wikipedia): report failed queries instead of empty results

**OpenAdaptAI/openadapt-evals**

- [#371](https://github.com/OpenAdaptAI/openadapt-evals/pull/371) fix: score WAA tasks that declare no expected in evaluate_server.py
- [#370](https://github.com/OpenAdaptAI/openadapt-evals/pull/370) fix: run postconfig execute and launch steps in evaluate_server.py
- [#369](https://github.com/OpenAdaptAI/openadapt-evals/pull/369) fix: pass evaluator options to WAA metrics in evaluate_server.py

**rhesis-ai/rhesis**

- [#3633](https://github.com/rhesis-ai/rhesis/pull/3633) fix(sdk): keep only twin criteria on exact text
- [#3614](https://github.com/rhesis-ai/rhesis/pull/3614) fix(sdk): match verdicts that echo the prompt label or add a period
- [#3603](https://github.com/rhesis-ai/rhesis/pull/3603) fix(sdk): don't reuse a duplicated verdict for a skipped contract criterion

**agi-brain/xuance**

- [#237](https://github.com/agi-brain/xuance/pull/237) [Fix] Keep each environment's own global state in PyTorch off-policy MARL
- [#236](https://github.com/agi-brain/xuance/pull/236) [Fix] Return the observations as the global state of RoboticWarehouse

**comet-ml/opik**

- [#10587](https://github.com/comet-ml/opik/pull/10587) [issue-10586] [SDK] fix: keep BLEU weights when truncation leaves only zeros
- [#9503](https://github.com/comet-ml/opik/pull/9503) [issue-9502] [SDK] fix: keep an item's own id in evaluate_on_dict_items

**Farama-Foundation/Gymnasium**

- [#1959](https://github.com/Farama-Foundation/Gymnasium/pull/1959) Fix `FuncEnv.transform` not transforming `transition_info`
- [#1837](https://github.com/Farama-Foundation/Gymnasium/pull/1837) Fix `generate_random_map` hanging for `size=1` or `p=0`

**HarnessRouter/harnessrouter**

- [#1136](https://github.com/HarnessRouter/harnessrouter/pull/1136) fix(tag): keep the # of C# at the end of a WhatsApp heading
- [#997](https://github.com/HarnessRouter/harnessrouter/pull/997) A wait the provider names in minutes and seconds (7m12s) is passed on

**Hebbian-Robotics/hflow**

- [#923](https://github.com/Hebbian-Robotics/hflow/pull/923) fix(server): stop labelling minimum measurements as minutes on the timeline
- [#860](https://github.com/Hebbian-Robotics/hflow/pull/860) fix(episode): read protobuf message fields in to_numpy and to_arrow

**HKUDS/RAG-Anything**

- [#591](https://github.com/HKUDS/RAG-Anything/pull/591) fix(modalprocessors): parse replies with line breaks inside JSON strings
- [#575](https://github.com/HKUDS/RAG-Anything/pull/575) fix(modalprocessors): don't cut regex fallback fields at escaped quotes

**i-am-bee/beeai-framework**

- [#2318](https://github.com/i-am-bee/beeai-framework/pull/2318) fix(adapters): send files to LangChain models in their format
- [#2229](https://github.com/i-am-bee/beeai-framework/pull/2229) fix(memory): evict consecutive tool calls with their results in Python TokenMemory

**open-thought/reasoning-gym**

- [#620](https://github.com/open-thought/reasoning-gym/pull/620) Fix knight_swap impossible puzzles that are solvable on the shown board
- [#619](https://github.com/open-thought/reasoning-gym/pull/619) Keep the time and UTC offset in time_intervals weekday datetimes

**py-pdf/fpdf2**

- [#2514](https://github.com/py-pdf/fpdf2/pull/2514) write_html: render the text before an <img> above the image
- [#2332](https://github.com/py-pdf/fpdf2/pull/2332) write_html: read CSS property names without regard to case

**RobertTLange/gymnax**

- [#146](https://github.com/RobertTLange/gymnax/pull/146) fix(minatar): stop Asterix spawns from overwriting a live entity
- [#145](https://github.com/RobertTLange/gymnax/pull/145) fix: stop MountainCarContinuous at the left wall like Gymnasium

**Simon-He95/markstream-vue**

- [#916](https://github.com/Simon-He95/markstream-vue/pull/916) fix(parser): keep escaped asterisks literal inside bold, links and other spans
- [#888](https://github.com/Simon-He95/markstream-vue/pull/888) fix(parser): keep the no-newline marker out of split diff code

**uoftcprg/pokerkit**

- [#68](https://github.com/uoftcprg/pokerkit/pull/68) Count missed small blinds as dead money in PokerStars hands
- [#59](https://github.com/uoftcprg/pokerkit/pull/59) Keep the commentary of board dealing actions

**0sec-labs/0security**

- [#1645](https://github.com/0sec-labs/0security/pull/1645) fix(bench): keep a saved result when the spend cap skips a scan

**ag2ai/ag2**

- [#3914](https://github.com/ag2ai/ag2/pull/3914) fix(tealtiger): reserve the call cost before the rate-limit wait

**AgentWorkforce/relay**

- [#2560](https://github.com/AgentWorkforce/relay/pull/2560) fix(cli): accept every listed type in MCP action tool inputs

**AI4Finance-Foundation/ElegantRL**

- [#500](https://github.com/AI4Finance-Foundation/ElegantRL/pull/500) Fix prioritized replay sampling and its crash during training

**apache/burr**

- [#1113](https://github.com/apache/burr/pull/1113) fix(core): use format kwarg in visualize when the path has no suffix

**BerriAI/litellm**

- [#44230](https://github.com/BerriAI/litellm/pull/44230) fix(streaming): restore the token estimate for streams that send no usage

**BetterDB-inc/monitor**

- [#883](https://github.com/BetterDB-inc/monitor/pull/883) Use approved per-category thresholds in cache threshold recommendations

**blazickjp/arxiv-mcp-server**

- [#318](https://github.com/blazickjp/arxiv-mcp-server/pull/318) fix: accept arXiv abs/pdf URLs that carry a query string or fragment

**brekkylab/backlot**

- [#2114](https://github.com/brekkylab/backlot/pull/2114) gmail: a long run of digits and a unit in a larger:, smaller: or size: value is read as a shorter size is

**EuroEval/EuroEval**

- [#2516](https://github.com/EuroEval/EuroEval/pull/2516) fix: keep LiteLLM scores aligned when a response has malformed logprobs

**EvolvingLMMs-Lab/lmms-eval**

- [#1977](https://github.com/EvolvingLMMs-Lab/lmms-eval/pull/1977) fix(csbench): ask for one of A, B, C or D in the four-option MCQ prompt

**Farama-Foundation/MO-Gymnasium**

- [#206](https://github.com/Farama-Foundation/MO-Gymnasium/pull/206) Add the 18-step enemy-free tour to the resource-gathering Pareto front

**future-agi/traceAI**

- [#955](https://github.com/future-agi/traceAI/pull/955) fix(fi-instrumentation-otel): strip trailing slash from FI_BASE_URL in eval requests

**generalaction/emdash**

- [#3846](https://github.com/generalaction/emdash/pull/3846) fix(ssh): ignore trailing comments and negated Host patterns

**getagentseal/codeburn**

- [#2224](https://github.com/getagentseal/codeburn/pull/2224) Gemini: read tool calls from JSONL sessions

**gpustack/gpustack**

- [#7609](https://github.com/gpustack/gpustack/pull/7609) fix(hub): match the Hugging Face mmproj file only next to main weights

**haris-musa/excel-mcp-server**

- [#391](https://github.com/haris-musa/excel-mcp-server/pull/391) fix(calc): leave CELL("width") uncalculated for every column of a shared width

**huozhi/sugar-high**

- [#372](https://github.com/huozhi/sugar-high/pull/372) fix: keep the text of an open tag that is missing its `>`

**jianchang512/pyvideotrans**

- [#1741](https://github.com/jianchang512/pyvideotrans/pull/1741) fix(tts): read Chinese numbers with thousands separators as one number

**Leeroo-AI/kapso**

- [#258](https://github.com/Leeroo-AI/kapso/pull/258) fix(report): an unverified or unjudged attempt is never the deliverable

**microsoft/FLAML**

- [#1745](https://github.com/microsoft/FLAML/pull/1745) fix: keep the inclusive qlograndint upper bound in OptunaSearch.convert_search_space

**mobile-next/mobile-mcp**

- [#627](https://github.com/mobile-next/mobile-mcp/pull/627) fix: let mobile_set_location set a latitude south of the equator

**mozilla-ai/any-llm**

- [#1832](https://github.com/mozilla-ai/any-llm/pull/1832) fix(openrouter): stop forwarding reasoning as a create() kwarg

**nestjs/nest**

- [#19054](https://github.com/nestjs/nest/pull/19054) fix(node): register a route on each path of a list passed to get()

**niklasf/python-chess**

- [#1257](https://github.com/niklasf/python-chess/pull/1257) Split alpha from custom SVG arrow colors

**NVIDIA-NeMo/labs-molt**

- [#380](https://github.com/NVIDIA-NeMo/labs-molt/pull/380) fix(grader): do not pair a mentioned <answer> tag with the real answer

**omnara-ai/omnara**

- [#1088](https://github.com/omnara-ai/omnara/pull/1088) fix(web): carry rounded seconds into minutes in trace durations

**openlit/openlit**

- [#2351](https://github.com/openlit/openlit/pull/2351) fix(python-sdk): remove LangChain wrappers on uninstrument

**oumi-ai/oumi**

- [#2849](https://github.com/oumi-ai/oumi/pull/2849) fix(inference): send a list system message to Anthropic as text blocks

**pikepdf/pikepdf**

- [#804](https://github.com/pikepdf/pikepdf/pull/804) fix: map the Symbol glyphs phi, phi1, product and summation correctly

**pipecat-ai/pipecat**

- [#7650](https://github.com/pipecat-ai/pipecat/pull/7650) Read "00:00" as "midnight", not "zero o'clock"

**PostHog/posthog-python**

- [#1446](https://github.com/PostHog/posthog-python/pull/1446) fix(ai): keep caller token counts on streamed generations

**preferencemodel/karotte**

- [#141](https://github.com/preferencemodel/karotte/pull/141) Anchor the RegexJudge examples to the end of the reply

**pydantic/genai-prices**

- [#1104](https://github.com/pydantic/genai-prices/pull/1104) Price deepseek-chat and deepseek-reasoner after DeepSeek ended off-peak pricing

**ReactiveX/RxPY**

- [#947](https://github.com/ReactiveX/RxPY/pull/947) fix(observable): accept a zero delay in generate_with_relative_time

**remsky/Kokoro-FastAPI**

- [#638](https://github.com/remsky/Kokoro-FastAPI/pull/638) fix(web): keep a root path that starts with /web

**samanhappy/mcphub**

- [#2004](https://github.com/samanhappy/mcphub/pull/2004) fix(openapi): convert boolean exclusive bounds in imported schemas

**SeraphimSerapis/tool-eval-bench**

- [#429](https://github.com/SeraphimSerapis/tool-eval-bench/pull/429) fix(mmlu): read a label alone on the first line above an explanation

**stacklok/toolhive**

- [#7728](https://github.com/stacklok/toolhive/pull/7728) Sort env vars in k8s export output

**thelettercompany/letter**

- [#73](https://github.com/thelettercompany/letter/pull/73) fix(crawl): code blocks keep their indentation

**theopenco/llmgateway**

- [#5738](https://github.com/theopenco/llmgateway/pull/5738) fix(gateway): route Tencent streams as OpenAI

**traccia-ai/traccia-py**

- [#133](https://github.com/traccia-ai/traccia-py/pull/133) fix(rate-limiter): stop blocking on spans that will be dropped anyway

**ucbepic/docetl**

- [#566](https://github.com/ucbepic/docetl/pull/566) fix(validation): do not lowercase object field names and enum values

**UiPath/coder_eval**

- [#311](https://github.com/UiPath/coder_eval/pull/311) fix(grading): refuse NaN and Infinity in json_check

<sub>Updated daily from the GitHub search API by <code>scripts/upstream.py</code>.</sub>

</details>
<!-- UPSTREAM:END -->

#### Things I've built

| | |
|:-|:-|
| [**ARES**](https://github.com/zuraiz-anjum/ares-research) | A 27-node LangGraph system with 14 research modes that turns a question into a cited report. A fact checker and a critic send weak drafts back. RAG over ChromaDB, failover across four LLM providers, 123 tests. |
| [**grader-redteam**](https://github.com/zuraiz-anjum/grader-redteam) | Throws a battery of cheats at any grader and reports which ones get through. A naive grader misses 9 of 11 checks; a hardened one misses none. Write-up: [how models cheat graders](https://github.com/zuraiz-anjum/grader-redteam/blob/main/docs/how-models-cheat-graders.md). |
| [**weather-aware-truck-routing**](https://github.com/zuraiz-anjum/weather-aware-truck-routing) | React and Django app for a dispatcher: three routes, the weather each one meets at the hour the truck gets there, a risk level per stretch and a 48-hour corridor heatmap. 181 backend tests. [Live app](https://weather-aware-truck-routing-smxk.onrender.com). |
| [**pearls-aqi**](https://github.com/zuraiz-anjum/pearls-aqi) | Three-day air quality forecast for Lahore that retrains and republishes itself on GitHub Actions. Next-day RMSE 13.1, 42% better than persistence on embargoed out-of-fold data. [Live page](https://zuraiz-anjum.github.io/pearls-aqi/). |
| [**pk-wiki-integrity-lakehouse**](https://github.com/zuraiz-anjum/pk-wiki-integrity-lakehouse) | Spark and Delta pipeline tracking edits and reverts on the Urdu, Punjabi, Sindhi and Pashto Wikipedias. Idempotent MERGE writes, schema drift quarantine, audit tables. |

#### What I work with

Python, TypeScript, React, Node, Express, MongoDB, Django, FastAPI, PostgreSQL, LangGraph, ChromaDB, PyTorch, Spark, Docker, GitHub Actions.

<br>

zuraizwork@gmail.com

<sub>If you're building an LLM product, an agent or an eval and want someone who checks that a pass means what it should, I'd like to hear about it.</sub>
