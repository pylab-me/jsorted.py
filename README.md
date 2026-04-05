# jsorted.py
**The Universal Logic-Based JSONC Sorter & Refactor**

`jsorted.py` is a battle-hardened, zero-dependency Python engine designed to deep-sort and refactor any **JSONC** (JSON with Comments) configuration. 

While initially "hardened" to handle the chaotic, deeply nested, and non-standard syntax of complex network configs (like Xray/V2Ray), it is a **100% universal solution** for VS Code settings, `tsconfig.json`, and any other comment-heavy JSON files.

---

## ✨ Key Features

- **Universal Logical Sorting**: Performs alphabetical key sorting while maintaining strict "downward attachment" of comments to their respective keys.
- **Inline-to-Before Promotion**: Automatically moves inline comments (`//`) to the line *preceding* the key, transforming dense configs into clean, documented structures.
- **Physical Debris Suppression**: Intelligently purges redundant commas (`,,,`) and "orphan" commas (`,}`) left behind by manual editing.
- **Recursive Logical Welding**: Utilizes a "Strip-Sort-Weld" pipeline, ensuring 100% syntactical integrity of commas across all nesting levels.

---

## 🚀 Quick Start

### Prerequisites
- Python 3.6+ (No external dependencies required)

### Usage
```bash
python3 jsorted.py <input_file.json> > <output_file.json>
```

---

## 🛠 Integration & Scenarios

### 1. PyCharm / IntelliJ IDEA (External Tools)
Integrate `jsorted.py` directly into your IDE workflow:
1. Go to **Settings** > **Tools** > **External Tools**.
2. Click **+** to add a new tool:
   - **Name**: `J-Sorted`
   - **Program**: `python3` (or the path to your python executable)
   - **Arguments**: `$FilePath$` (Ensure you have saved the file first)
   - **Working directory**: `$ProjectFileDir$`
3. Now you can right-click any JSON/JSONC file and select **External Tools** > **J-Sorted**.

### 2. VS Code (Task Runner)
Add this to your `.vscode/tasks.json`:
```json
{
    "label": "JSorted: Refactor Current File",
    "type": "shell",
    "command": "python3 /path/to/jsorted.py ${file}",
    "problemMatcher": []
}
```

### 3. Git Pre-commit Hook
Keep your repo configs clean automatically. Add this to `.git/hooks/pre-commit`:
```bash
python3 scripts/jsorted.py config/default.json > config/default.json.tmp && mv config/default.json.tmp config/default.json
git add config/default.json
```

### 4. Linux/macOS Alias
Add this to your `.bashrc` or `.zshrc`:
```bash
alias jsort='python3 /absolute/path/to/jsorted.py'
```
Then just run: `jsort config.json`

---

## 🛡 Philosophy
> "Don't fight the user's habits; provide a robust logical gateway that transforms any chaotic input into a standardized, elegant output."

---

## 📄 License
MIT License. Feel free to use, modify, and distribute.
```

---

## 2. GitHub 仓库设置建议

- **Repository Name**: `jsorted`
- **Description**: The ultimate universal logic-based JSONC sorter & refactor engine. Hardened for complex nesting and comment-heavy configurations.
- **Topics (Tags)**: `json`, `jsonc`, `sorter`, `refactor`, `python`, `xray`, `v2ray`, `configuration-management`, `clean-code`.

---

## 3. PyCharm 使用进阶说明 (User Guide)

如果你想在 PyCharm 中获得更好的体验，可以配置 **File Watcher**（文件监听器）：

1. 安装 PyCharm 插件：**File Watchers**。
2. 进入 **Settings** > **Tools** > **File Watchers**。
3. 点击 **+** 并选择 `custom`：
   - **File type**: JSON (或 JSONC)
   - **Program**: `python3`
   - **Arguments**: `/path/to/jsorted.py $FilePath$`
   - **Output paths to refresh**: `$FilePath$`
4. **效果**：每当你按下 `Ctrl + S` 保存文件时，`jsorted.py` 会自动运行并瞬间帮你排好序、升好注释、焊好逗号。

---

## 4. 更多使用场景 (The "100max" Adaptation)

1.  **CI/CD Pipeline**: 在部署 Xray 服务之前，通过 `jsorted.py` 检查并格式化配置，防止因为一个多余的逗号导致服务启动失败。
2.  **Configuration Migration**: 当你从别人的仓库拷贝了一段凌乱的配置代码时，直接丢进 `jsorted.py` 瞬间将其“归一化”为你自己的风格。
3.  **Team Collaboration**: 团队成员提交配置时风格不一？统一强制使用 `jsorted.py` 过滤，这样 Git Diff 就会非常干净，只显示逻辑改动，不显示格式改动。
4.  **Learning Tool**: 通过阅读 `jsorted.py` 生成的“Before-Comment”风格配置，新手能更清晰地理解复杂的 JSON 结构嵌套关系。
