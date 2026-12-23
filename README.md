<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/neofetch-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/neofetch-light.svg">
  <img alt="tang-ontheway terminal neofetch" src="./assets/neofetch-dark.svg" width="860">
</picture>

<br/>

<p align="center">
  <a href="https://github.com/tang-ontheway?tab=followers"><img src="https://img.shields.io/github/followers/tang-ontheway?label=Follow&style=flat-square&color=1f6feb" alt="GitHub Followers" /></a>
  <a href="https://github.com/pulls?q=is%3Apr+author%3Atang-ontheway+is%3Amerged"><img src="https://img.shields.io/badge/Accepted_OSS_PRs-24-8957e5?style=flat-square&logo=github" alt="Accepted OSS PRs" /></a>
  <img src="https://img.shields.io/badge/Intern-京东_JoyInside_→_滴滴_MPT-238636?style=flat-square" alt="Internships" />
  <img src="https://visitor-badge.laobi.icu/badge?page_id=tang-ontheway.tang-ontheway&left_color=30363d&right_color=1f6feb" alt="Visitor Count" />
</p>

</div>

---

### `>_ $ cat internships.log`

```text
[实习 / Intern] 滴滴 MPT        (Current / Recent)
[实习 / Intern] 京东 JoyInside  (Previous)
```

> 专注方向：**Agentic Systems** · **LLMOps** · **AI 安全评测** · **数据库/推理基础设施** · **MCP / ACP 协议**

---

### `>_ $ gh pr list --author tang-ontheway --tier top-oss`

> 优先展示 **Google、Microsoft、DuckDB、AWS Strands、Goose、LibreChat、Arize Phoenix、Letta** 等顶流大厂及行业核心开源项目的已合入 PR（含 Google Copybara 内部合入及 Maintainer 保留 Author/Co-Author 署名合入）。

| 机构 / 项目 | 仓库 & PR | 领域 / 语言 | 核心贡献 |
| :--- | :--- | :--- | :--- |
| **Google** | **[google/adk-python#8175](https://github.com/google/adk-python/pull/8175)**<br/><sub>Copybara 合入 · `8b49307`</sub> | Agent&nbsp;框架<br/>`Python` | 修复 `FsspecArtifactService` 未拒绝层级路径命名冲突的问题 |
| **Google** | **[google/adk-python#8044](https://github.com/google/adk-python/pull/8044)**<br/><sub>Copybara 合入 · `c557140`</sub> | Agent&nbsp;框架<br/>`Python` | 将 OAuth2 code exchange 改为异步 `await`，避免阻塞事件循环 |
| **Microsoft** | **[microsoft/PyRIT#4335](https://github.com/microsoft/PyRIT/pull/4335)**<br/><sub>Merged · 2026-12-02</sub> | AI&nbsp;安全评测<br/>`Python` | 将 `PDFConverter` 阻塞式 PDF 生成与叠加移出 `asyncio` 事件循环，消除并发卡顿 |
| **DuckDB**<br/><sub>44k+ ★</sub> | **[duckdb/duckdb#30453](https://github.com/duckdb/duckdb/pull/30453)**<br/><sub>Merged · 2026-12-16</sub> | 数据库引擎<br/>`C++` | 修复 `LogicalPlanStatement` 下 `query_sql` 为空时 Profiler 无法渲染节点树的问题 |
| **AWS Strands**<br/><sub>9.5k+ ★</sub> | **[strands-agents/harness-sdk#6968](https://github.com/strands-agents/harness-sdk/pull/6968)**<br/><sub>Merged · 2026-12-10</sub> | Agent&nbsp;SDK<br/>`Rust` | 修复 `KeywordSearchStrategy` 无法匹配英文词形变化（inflected forms）的检索问题 |
| **Goose**<br/><sub>57k+ ★</sub> | **[aaif-goose/goose#14079](https://github.com/aaif-goose/goose/pull/14079)**<br/>**[aaif-goose/goose#13683](https://github.com/aaif-goose/goose/pull/13683)**<br/>**[aaif-goose/goose#13531](https://github.com/aaif-goose/goose/pull/13531)**<br/>**[aaif-goose/goose#13385](https://github.com/aaif-goose/goose/pull/13385)** | Coding&nbsp;Agent<br/>`Rust` | 累计 **4 个 Merged PR**：Anthropic MCP 空 description 兼容、Responses API reasoning `id` 保留回放、symlink 技能文件加载、导出会话 `stdout` EPIPE 防 panic |
| **LibreChat**<br/><sub>48k+ ★</sub> | **[LibreChat-AI/LibreChat#18206](https://github.com/LibreChat-AI/LibreChat/pull/18206)**<br/>**[LibreChat-AI/agents#685](https://github.com/LibreChat-AI/agents/pull/685)**<br/>**[LibreChat-AI/LibreChat#19067](https://github.com/LibreChat-AI/LibreChat/pull/19067)** <sub>Co-Author</sub><br/>**[LibreChat-AI/LibreChat#18204](https://github.com/LibreChat-AI/LibreChat/pull/18204)** <sub>Co-Author</sub><br/>**[LibreChat-AI/agents#760](https://github.com/LibreChat-AI/agents/pull/760)** · **[#758](https://github.com/LibreChat-AI/agents/pull/758)** <sub>Rebased</sub> | AI&nbsp;平台 / Agent<br/>`TypeScript` | 累计 **6 个已合入 PR**：OpenRouter 流式 usage 去重、批量工具调用顺序控制、`tool_search` 状态上报、MCP 指令回退、权限加载竞态及弹窗滚动修复 |
| **Arize Phoenix**<br/><sub>12k+ ★</sub> | **[Arize-ai/phoenix#18105](https://github.com/Arize-ai/phoenix/pull/18105)**<br/><sub>Merged · 2026-12-02</sub> | LLMOps<br/>`Python` | 在 `UsersDataLoader` 与 `VersionAuthorsDataLoader` 中通过 `load_only` 限制查询列，避免加载多余敏感字段并优化查询性能 |
| **Letta (MemGPT)** | **[letta-ai/letta-code#5750](https://github.com/letta-ai/letta-code/pull/5750)** <sub>Co-Author · `#5943`</sub><br/>**[letta-ai/letta-code#5519](https://github.com/letta-ai/letta-code/pull/5519)** <sub>Co-Author · `#5940`</sub> | Stateful&nbsp;Agent<br/>`TypeScript` | 累计 **2 个已合入 PR**：只读 `turn-finished` 检查无锁快路径性能优化、本地会话搜索相关性排序与分页修复 |

> ⚡ **近期已获 Maintainer Approved（待合入）**：**NVIDIA** — **[NVIDIA/TensorRT-LLM#24161](https://github.com/NVIDIA/TensorRT-LLM/pull/24161)**（`CUDA / C++`，量化 kernel full-warp fast path 性能优化）

<details>
<summary>🔄 完整自动同步记录（GitHub Actions 每日更新，含其余外部 Merged PR）</summary>

<br/>

<!--START_SECTION:recent-merged-prs-->
- `2026-12-22` · **[LibreChat-AI/LibreChat#20140](https://github.com/LibreChat-AI/LibreChat/pull/20140)** — fix(skills): upload bundled files for manual and always-apply primed skills on the turn they are primed
- `2026-12-22` · **[LibreChat-AI/LibreChat#19206](https://github.com/LibreChat-AI/LibreChat/pull/19206)** — fix(api): resolve Windows path and fixture portability issues in staticCache and Legacy API tests
- `2026-12-16` · **[duckdb/duckdb#30453](https://github.com/duckdb/duckdb/pull/30453)** — Profiler: render profiling node tree when query_sql is empty (LogicalPlanStatement)
- `2026-12-10` · **[strands-agents/harness-sdk#6968](https://github.com/strands-agents/harness-sdk/pull/6968)** — fix(storage): match inflected English word forms in KeywordSearchStrategy (Rust)
- `2026-12-08` · **[aaif-goose/goose#13683](https://github.com/aaif-goose/goose/pull/13683)** — fix(responses): preserve reasoning item id in ThinkingContentBlock and replay
- `2026-12-08` · **[aaif-goose/goose#14079](https://github.com/aaif-goose/goose/pull/14079)** — fix(anthropic): omit description field when MCP tool has no description
- `2026-12-02` · **[Arize-ai/phoenix#18105](https://github.com/Arize-ai/phoenix/pull/18105)** — fix(api): restrict user columns loaded in UsersDataLoader and VersionAuthorsDataLoader
- `2026-12-02` · **[microsoft/PyRIT#4335](https://github.com/microsoft/PyRIT/pull/4335)** — fix(converter): run PDF generation and overlay off the event loop in PDFConverter
- `2026-11-16` · **[LibreChat-AI/LibreChat#18206](https://github.com/LibreChat-AI/LibreChat/pull/18206)** — fix(skills): enable vertical scroll on skill creation dialogs
- `2026-11-16` · **[LibreChat-AI/agents#685](https://github.com/LibreChat-AI/agents/pull/685)** — fix(openrouter): avoid double-counting response_metadata.usage and preserve provider
- `2026-11-16` · **[aaif-goose/goose#13531](https://github.com/aaif-goose/goose/pull/13531)** — fix(skills): load supporting files for skills under symlinked directories
- `2026-11-13` · **[aaif-goose/goose#13385](https://github.com/aaif-goose/goose/pull/13385)** — fix(cli): handle a closed stdout pipe when exporting a session
<!--END_SECTION:recent-merged-prs-->

</details>

---

### `>_ $ echo $TECH_STACK`

<p align="left">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/C++-00599C?style=flat-square&logo=cplusplus&logoColor=white" alt="C++" />
  <img src="https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white" alt="Rust" />
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript" />
  <img src="https://img.shields.io/badge/Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white" alt="Node.js" />
  <img src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB" alt="React" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker" />
  <img src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white" alt="Git" />
</p>

<br/>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tang-ontheway/tang-ontheway/output/github-contribution-grid-snake-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tang-ontheway/tang-ontheway/output/github-contribution-grid-snake.svg">
    <img alt="github contribution grid snake animation" src="https://raw.githubusercontent.com/tang-ontheway/tang-ontheway/output/github-contribution-grid-snake.svg">
  </picture>
</div>
