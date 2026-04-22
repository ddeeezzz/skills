#!/usr/bin/env python3
"""
文件用途：按“会话记录模板”写入或追加会话关键信息。
核心流程：解析参数 -> 计算目标文件 -> 标题与文件名对齐 -> 写入本次/增量会话记录 -> 落盘。
输入输出：输入为命令行参数；输出为更新后的 markdown 文件。
依赖说明：仅依赖 Python 标准库。
维护说明：时间粒度固定到“天”；同一文档首条为“本次会话记录”，后续为“增量会话记录”。
"""

# 标准库：用于命令行参数解析
import argparse
# 标准库：用于日期时间处理
from datetime import datetime
# 标准库：用于文件路径处理
from pathlib import Path
# 标准库：用于正则处理文件名合法字符
import re
# 标准库：用于控制台编码设置
import sys

# 常量：首次记录章节标题模板（时间粒度：天）
INITIAL_TITLE = "## 本次会话记录（{date}）"
# 常量：后续记录章节标题模板（时间粒度：天）
INCREMENTAL_TITLE = "## 增量会话记录（{date}）"
# 常量：Windows 文件名非法字符正则
INVALID_FILENAME_RE = re.compile(r'[<>:"/\\|?*]')


def _sanitize_name(raw_name: str) -> str:
    """将会话目的转为可用文件名。"""
    name = raw_name.strip()
    if not name:
        return "会话记录"
    name = INVALID_FILENAME_RE.sub("_", name)
    name = re.sub(r"\s+", "_", name)
    name = name.strip("._")
    return name or "会话记录"


def _write_utf8_nobom(path: Path, text: str) -> None:
    """以 UTF-8 无 BOM 写入文件，并统一换行符为 \n。"""
    with path.open("w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def _ensure_blank_line_around_headings(content: str) -> str:
    """确保所有 markdown 标题行（# 开头）上下至少各有一个空行。"""
    lines = content.splitlines()
    out: list[str] = []

    for i, line in enumerate(lines):
        is_heading = line.startswith("#")

        if is_heading and out and out[-1].strip() != "":
            out.append("")

        out.append(line)

        if is_heading:
            next_line = lines[i + 1] if i + 1 < len(lines) else None
            if next_line is not None and next_line.strip() != "":
                out.append("")

    return "\n".join(out).rstrip() + "\n"


def _normalize_doc_title(content: str, doc_stem: str) -> str:
    """确保文档一级标题与文件名一致。"""
    expected_title = f"# {doc_stem}"
    lines = content.splitlines()
    if not lines:
        return expected_title + "\n\n"

    first_nonempty = None
    for i, line in enumerate(lines):
        if line.strip():
            first_nonempty = i
            break

    if first_nonempty is None:
        return expected_title + "\n\n"

    if lines[first_nonempty].startswith("# "):
        lines[first_nonempty] = expected_title
        return "\n".join(lines).rstrip() + "\n"

    return expected_title + "\n\n" + content.lstrip("\n")


def _build_block(title: str, requests: list[str], actions: list[str], results: list[str]) -> str:
    """构建标准会话记录块文本。"""
    req_lines = "\n".join([f"- {x}" for x in requests]) if requests else "- （待补充）"
    act_lines = "\n".join([f"- {x}" for x in actions]) if actions else "- （待补充）"
    res_lines = "\n".join([f"- {x}" for x in results]) if results else "- （待补充）"

    return (
        f"{title}\n\n"
        f"### 1. 用户诉求\n\n"
        f"{req_lines}\n\n"
        f"### 2. 本次会话实际动作\n\n"
        f"{act_lines}\n\n"
        f"### 3. 会话结果\n\n"
        f"{res_lines}\n"
    )


def main() -> int:
    """主入口，完成参数解析和文件写入。"""
    parser = argparse.ArgumentParser(description="更新会话记录文档")
    parser.add_argument("--project-root", default="M:/MyTest/working/music_video_pipeline", help="项目根目录")
    parser.add_argument("--log-file", default="", help="目标日志文件，默认按会话目的生成")
    parser.add_argument("--session-purpose", default="会话记录", help="会话目的；默认用于生成文件名与一级标题")
    parser.add_argument("--date", default="", help="记录日期 YYYY-MM-DD，默认当天")
    parser.add_argument("--encoding-mode", choices=["default", "utf8-strict"], default="utf8-strict", help="编码模式")
    parser.add_argument("--requests", action="append", default=[], help="用户诉求，可传多次")
    parser.add_argument("--actions", action="append", default=[], help="实际动作，可传多次")
    parser.add_argument("--results", action="append", default=[], help="会话结果，可传多次")

    args = parser.parse_args()

    if args.encoding_mode == "utf8-strict":
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
            sys.stderr.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

    date_text = args.date.strip() or datetime.now().strftime("%Y-%m-%d")
    project_root = Path(args.project_root)
    doc_stem = _sanitize_name(args.session_purpose)

    if args.log_file:
        log_file = Path(args.log_file)
    else:
        log_file = project_root / "docs" / "会话列表" / f"{doc_stem}.md"

    log_file.parent.mkdir(parents=True, exist_ok=True)

    if log_file.exists():
        content = log_file.read_text(encoding="utf-8")
    else:
        content = ""

    content = _normalize_doc_title(content, log_file.stem)

    has_initial = "## 本次会话记录（" in content
    title_tpl = INCREMENTAL_TITLE if has_initial else INITIAL_TITLE

    block = _build_block(title_tpl.format(date=date_text), args.requests, args.actions, args.results)
    new_content = content.rstrip() + "\n\n" + block + "\n"

    new_content = _ensure_blank_line_around_headings(new_content)
    _write_utf8_nobom(log_file, new_content)
    print(f"已更新会话记录：{log_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())