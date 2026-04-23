---
name: session-log-writer
description: 当用户明确要求“更新会话记录/写会话记录/追加今日会话记录”时，按项目模板把会话关键信息写入指定 markdown 文件；仅记录诉求、动作、结果，不写实现细节。
---

# session-log-writer

## 适用场景

- 用户明确要求更新会话记录文档。
- 需要把当前会话内容沉淀到 `docs/会话列表` 下的固定文件。

## 默认路径约定

- 项目根目录默认：`M:/MyTest/working/music_video_pipeline`
- 模板文件默认：`<PROJECT_ROOT>/docs/会话列表/模板.md`
- 记录文件默认：`<PROJECT_ROOT>/docs/会话列表/<会话目的>.md`
- 默认会话目的：`会话记录`

若用户显式指定了项目根目录或目标记录文件，优先使用用户提供路径。

## 执行规则（强约束）

1. 仅在用户显式要求时写入记录文件；默认不主动更新。
2. 若仅出现文件路径或“继续会话”，且没有明确说明更新/追加/写会话记录，默认视为“围绕该主题讨论”，不更新会话记录。
3. 会话记录时间粒度不得细于“天”，仅使用 `YYYY-MM-DD`。
4. 同一文档遵循：
   - 首次写入使用 `## 本次会话记录（YYYY-MM-DD）`
   - 后续写入统一使用 `## 增量会话记录（YYYY-MM-DD）`
5. 记录内容只包含：`用户诉求`、`本次会话实际动作`、`会话结果`。
6. 文档一级标题必须与文件名（不含扩展名）一致，且文件名与会话目的相关。
7. 禁止记录详细实现方案、内部推理细节、无关上下文。

## 快速执行

```bash
python scripts/update_session_log.py \
  --project-root "M:/MyTest/working/music_video_pipeline" \
  --session-purpose "会话记录" \
  --requests "用户要求重建简历分类" \
  --actions "删除旧简历并按岗位重建" \
  --results "生成9份岗位细分简历"
```

## 参数说明

- `--project-root`：项目根目录。
- `--log-file`：目标记录文件（可选，显式指定则优先使用）。
- `--session-purpose`：会话目的，默认 `会话记录`。
- `--date`：记录日期（可选，默认当天，格式 `YYYY-MM-DD`）。
- `--encoding-mode`：`default` 或 `utf8-strict`（默认 `utf8-strict`）。
- `--requests`：用户诉求，可传多次。
- `--actions`：本次动作，可传多次。
- `--results`：结果信息，可传多次。
