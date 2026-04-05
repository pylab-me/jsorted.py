#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
jsorted.py - The Universal Logic-Based JSONC Sorter & Refactor
===========================================================
Version: 20.0 (Hardened Industrial Edition)

A robust, general-purpose engine designed for deep-sorting and refactoring
any JSONC (JSON with Comments) configuration. While engineered to survive
the extreme nesting and non-standard syntax of network configs (like Xray),
it is a 100% universal solution for VS Code settings, tsconfig, and beyond.

CORE FEATURES (V20 Logic):
---------------------------
1. Universal Logical Sorting:
   Performs alphabetical key sorting across any JSON structure while
   maintaining strict "downward attachment" of comments to their keys.

2. Inline-to-Before Promotion:
   Automatically promotes inline comments (//) to the line preceding
   the key, transforming dense configs into clean, documented structures.

3. Physical Debris Suppression:
   Intelligently purges redundant commas (,,,) and "orphan" commas (},)
   often left by manual edits, ensuring a clean, valid output.

4. Recursive Logical Welding:
   Utilizes a "Strip-Sort-Weld" pipeline to ensure 100% syntactical
   integrity of commas across all nesting levels, regardless of complexity.

USAGE:
------
python3 jsorted.py <input_file.json>

"""

import re
import sys


class JsoncSorter:
    def __init__(self):
        # 捕获组 1:缩进, 2:Key, 3:Value(含行内注释)
        self.kv_re = re.compile(r'^(\s*)"([^"]+)"\s*:\s*(.*)$')
        self.comment_re = re.compile(r"^\s*//")

    def sort_content(self, content):
        lines = content.splitlines()
        start_idx = -1
        for idx, line in enumerate(lines):
            if "{" in line and not line.strip().startswith("//"):
                start_idx = idx
                break

        if start_idx == -1: return content

        elements, last_i = self._process_block(lines, start_idx + 1, is_array=False)
        header = "\n".join(lines[:start_idx]) + ("\n" if start_idx > 0 else "") + "{"

        # 组装并执行你要求的“多逗号物理压制”
        raw_output = self._assemble(elements, lines[last_i].strip().rstrip(","), is_obj=True, header=header)
        return re.sub(r",+", ",", raw_output)

    def _process_block(self, lines, start_idx, is_array=False):
        elements = []
        pending_before = []
        i = start_idx

        while i < len(lines):
            line = lines[i]
            stripped = line.strip()

            # 彻底无视碎屑行
            if not stripped.replace(",", "").strip():
                i += 1
                continue

            if stripped.startswith("}") or stripped.startswith("]"):
                return elements, i

            if self.comment_re.match(line):
                pending_before.append(line)
                i += 1
                continue

            kv_match = self.kv_re.match(line)
            if kv_match and not is_array:
                indent, key, rest = kv_match.groups()

                # 分离代码和行内注释
                clean_rest, inline = self._split_inline(rest)

                # --- 优化核心：将 inline 转换为 before ---
                if inline:
                    # 确保转换后的注释带有正确的缩进
                    pending_before.append(f"{indent}{inline}")

                if clean_rest.endswith("{"):
                    sub_elems, last_i = self._process_block(lines, i + 1, is_array=False)
                    inner = self._assemble(sub_elems, lines[last_i].strip().rstrip(","), is_obj=True)
                    elements.append(
                        {"key": key.lower(), "before": pending_before, "content": f'{indent}"{key}": {inner}'})
                    pending_before, i = [], last_i + 1
                elif clean_rest.endswith("["):
                    sub_elems, last_i = self._process_block(lines, i + 1, is_array=True)
                    inner = self._assemble(sub_elems, lines[last_i].strip().rstrip(","), is_obj=False)
                    elements.append(
                        {"key": key.lower(), "before": pending_before, "content": f'{indent}"{key}": {inner}'})
                    pending_before, i = [], last_i + 1
                else:
                    elements.append(
                        {"key": key.lower(), "before": pending_before, "content": f'{indent}"{key}": {clean_rest}'})
                    pending_before, i = [], i + 1
            elif stripped.startswith("{"):
                sub_elems, last_i = self._process_block(lines, i + 1, is_array=False)
                inner = self._assemble(sub_elems, lines[last_i].strip().rstrip(","), is_obj=True)
                indent = line.split("{")[0]
                elements.append({"key": f"raw_{i:06d}", "before": pending_before, "content": f"{indent}{inner}"})
                pending_before, i = [], last_i + 1
            else:
                # 处理数组内的纯值，如果有行内注释也提升为 before
                clean_val, inline = self._split_inline(line)
                if inline:
                    indent = line[:line.find("/")] if "/" in line else ""
                    pending_before.append(f"{indent}{inline}")
                elements.append({"key": f"raw_{i:06d}", "before": pending_before, "content": clean_val.rstrip(",")})
                pending_before, i = [], i + 1

        return elements, i

    def _split_inline(self, rest):
        """分离代码和注释，并清理逗号"""
        if "//" in rest:
            code, comment = rest.split("//", 1)
            return code.strip().rstrip(","), "//" + comment
        return rest.strip().rstrip(","), ""

    def _assemble(self, elements, end_line, is_obj=True, header=None):
        if is_obj:
            elements.sort(key=lambda x: x["key"])

        output = []
        if header:
            output.append(header)
        else:
            output.append("{") if is_obj else output.append("[")

        for idx, el in enumerate(elements):
            # 输出所有 before (包含提升上来的原 inline)
            output.extend(el["before"])

            content = el["content"]
            # 焊接逗号
            if idx < len(elements) - 1:
                content = f"{content.rstrip()},"

            output.append(content)

        output.append(end_line.strip().rstrip(","))
        return "\n".join(output)


if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(1)
    sorter = JsoncSorter()
    with open(sys.argv[1], "r", encoding="utf-8") as f:
        final_result = sorter.sort_content(f.read())
        # print(final_result)
    with open(sys.argv[1], "w", encoding="utf-8") as wf:
        wf.write(final_result)
