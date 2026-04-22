# Skills Workspace

这个目录用于集中管理你的自用 Codex skills。

## 目录结构

- `skills/`：实际可用的技能目录（每个 skill 一个子目录，内含 `SKILL.md`）。
- `templates/skill-template/`：新建 skill 的模板参考。
- `scripts/new-skill.ps1`：一键创建新 skill（会自动生成基础结构）。
- `docs/skills-index.md`：已创建技能索引与用途说明。

## 快速开始

1. 创建新 skill：
```powershell
pwsh .\scripts\new-skill.ps1 -Name my-skill
```

2. 在 `skills/my-skill/SKILL.md` 中补充触发描述和执行规则。

3. （可选）把稳定 skill 安装到 Codex 全局目录：
```powershell
Copy-Item -Recurse -Force .\skills\my-skill C:\Users\QWERT\.codex\skills\
```

4. 重启 Codex 让新 skill 生效。

## 命名建议

- 使用小写 + 连字符：`my-skill-name`
- 名称尽量表达动作：`session-log-writer`、`prompt-polisher`
