
import re
import shutil
import subprocess
import tempfile
import time
import requests

from pathlib import Path
from datetime import datetime

# =============== CONFIGURATION ===============

MODEL = "qwen2.5-coder:1.5b"
OLLAMA_URL = "http://localhost:11434/api/generate"

SOURCE_REPO = "https://github.com/geeky2311anup/Java-Concepts.git"
OUTPUT_FILE = Path("Java_Interview_Questions.md")

BRANCH = f"feature/java-question-{datetime.now().strftime('%Y%m%d-%H%M%S')}"

EXCLUDED_DIRS = {
    ".git", ".venv", "__pycache__", "node_modules", "bin"
}

PLACEHOLDERS = [
    "[Question title]",
    "[Java concept]",
    "[Complete problem statement]",
    "[Input and expected output]",
    "[Step-by-step explanation]",
    "[Complete Java solution]",
    "[Explain the example step by step]",
    "Return only the question in Markdown."
]


# =============== COMMAND HELPER ===============

def run(command, capture=False):
    print("\n>", " ".join(command))

    return subprocess.run(
        command,
        check=True,
        text=True,
        capture_output=capture
    )


# =============== CHECK REQUIREMENTS ===============

for tool in ["git", "gh", "javac", "java"]:
    if shutil.which(tool) is None:
        raise SystemExit(f"Required tool not found: {tool}")

if not requests:
    raise SystemExit("Requests library is unavailable.")


# =============== CHECK WORKING TREE ===============

status = subprocess.run(
    ["git", "status", "--porcelain"],
    capture_output=True,
    text=True,
    check=True
)

# The backup file is intentionally allowed to be untracked.
unexpected_changes = [
    line for line in status.stdout.splitlines()
    if line.strip() and line[3:] != "agent_backup.py"
]

if unexpected_changes:
    raise SystemExit(
        "Git working tree is not clean. Commit or stash other changes first:\n"
        + "\n".join(unexpected_changes)
    )


# =============== UPDATE MAIN ===============

run(["git", "checkout", "main"])
run(["git", "pull", "--ff-only", "origin", "main"])


# =============== FETCH JAVA REPOSITORY ===============

print("\nFetching Java Concepts repository...")

with tempfile.TemporaryDirectory() as temp_dir:

    source_dir = Path(temp_dir) / "Java-Concepts"

    run([
        "git", "clone",
        "--depth", "1",
        SOURCE_REPO,
        str(source_dir)
    ])

    source_files = []

    readme = source_dir / "README.md"

    if readme.exists():
        source_files.append(readme)

    for path in source_dir.rglob("*.java"):

        if any(part in EXCLUDED_DIRS for part in path.parts):
            continue

        source_files.append(path)

    if not source_files:
        raise SystemExit("No Java source material found.")

    print("Java source files found:", len(source_files))

    context_parts = []
    remaining = 9000

    for path in sorted(source_files):

        if remaining <= 0:
            break

        content = path.read_text(
            encoding="utf-8",
            errors="replace"
        )

        content = content[:remaining]

        context_parts.append(
            f"\n--- SOURCE: {path.relative_to(source_dir)} ---\n{content}"
        )

        remaining -= len(content)

    java_context = "\n".join(context_parts)


# =============== READ EXISTING QUESTIONS ===============

if OUTPUT_FILE.exists():
    previous_questions = OUTPUT_FILE.read_text(encoding="utf-8")
else:
    previous_questions = ""

# Remove sections containing known placeholder responses.
# This also cleans up the invalid question from the previous run.

sections = re.split(
    r"(?m)(?=^## Question \d+\s*:)",
    previous_questions
)

valid_sections = []

for section in sections:

    if not section.strip():
        continue

    if any(
        placeholder.lower() in section.lower()
        for placeholder in PLACEHOLDERS
    ):
        print("\nRemoving an invalid placeholder question.")
        continue

    valid_sections.append(section)

previous_questions = "\n\n".join(valid_sections).strip()

# Renumber existing valid questions using Python.
counter = 0

def renumber(match):
    global counter
    counter += 1
    return f"## Question {counter}:"

previous_questions = re.sub(
    r"(?m)^## Question \d+\s*:",
    renumber,
    previous_questions
)

question_number = counter + 1

print("Valid existing questions:", counter)
print("Generating question:", question_number)


# =============== AI PROMPT ===============

prompt = f"""
You are a professional Java interviewer and Java teacher.

Study the following material from the Java-Concepts repository:

{java_context}

Previous questions:

{previous_questions[-8000:]}

Generate EXACTLY ONE new Java interview coding question.

The question must:
1. Be based on the supplied Java concepts.
2. Be different from previous questions.
3. Be useful in technical interviews.
4. Have a complete and correct Java solution.
5. Include a meaningful example and expected output.
6. Explain the approach step by step.
7. Include a detailed dry run.
8. Include time and space complexity.
9. Include a COMPLETE standalone Java program.
10. Include a public static void main method.
11. Use a hardcoded example in main so the program runs without input.
12. Do not use a package declaration.
13. Do not write placeholders or instructions.
14. Do not generate multiple questions.

Return exactly this structure:

## Question {question_number}: Actual question title

**Topic:** Actual Java topic

**Difficulty:** Easy/Medium/Hard

### Problem
Actual problem statement.

### Example
Input and expected output.

### Approach
Detailed explanation.

### Java Solution
```java
public class Solution {{
    public static void main(String[] args) {{
        // Complete working example
    }}
}}
```

### Dry Run
Detailed step-by-step execution.

### Complexity Analysis
- Time Complexity: ...
- Space Complexity: ...

Return only the completed Markdown question.
"""


# =============== VALIDATION HELPERS ===============

def contains_placeholder(text):

    if any(
        item.lower() in text.lower()
        for item in PLACEHOLDERS
    ):
        return True

    # Reject generic bracketed instructions.
    if re.search(
        r"\[(?:insert|write|add|explain|provide)\b.*?\]",
        text,
        re.IGNORECASE
    ):
        return True

    return False


def validate_question(candidate):

    required_sections = [
        "### Problem",
        "### Example",
        "### Approach",
        "### Java Solution",
        "### Dry Run",
        "### Complexity Analysis"
    ]

    if contains_placeholder(candidate):
        return False, "Placeholder text detected."

    if "Return only the question" in candidate:
        return False, "Prompt instructions found in output."

    headings = re.findall(
        r"(?m)^## Question \d+\s*:",
        candidate
    )

    if len(headings) != 1:
        return False, "Expected exactly one question."

    if not all(s in candidate for s in required_sections):
        return False, "Required sections are missing."

    if len(candidate) < 500:
        return False, "Question is too short."

    code_match = re.search(
        r"```java\s*(.*?)```",
        candidate,
        re.DOTALL
    )

    if not code_match:
        return False, "Java code block missing."

    code = code_match.group(1).strip()

    if not re.search(r"\bpublic\s+static\s+void\s+main\s*\(", code):
        return False, "A complete main method is required."

    if not re.search(r"\bclass\s+[A-Za-z_$][\w$]*", code):
        return False, "Java class declaration missing."

    return True, code


# =============== GENERATE AND COMPILE ===============

new_question = None

for attempt in range(1, 4):

    print(f"\nAsking Qwen... Attempt {attempt}/3")

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        },
        timeout=300
    )

    response.raise_for_status()

    candidate = response.json()["response"].strip()

    # Remove outer Markdown fences if generated.
    if candidate.startswith("```markdown"):
        candidate = candidate[len("```markdown"):].strip()

        if candidate.endswith("```"):
            candidate = candidate[:-3].strip()

    match = re.search(
        r"(?m)^## Question \d+\s*:.*",
        candidate
    )

    if not match:
        print("Question heading missing.")
        continue

    candidate = candidate[match.start():].strip()

    valid, result = validate_question(candidate)

    if not valid:
        print("Validation failed:", result)
        continue

    java_code = result

    # Python, not Qwen, controls the question number.
    candidate = re.sub(
        r"(?m)^## Question \d+\s*:",
        f"## Question {question_number}:",
        candidate,
        count=1
    )

    # Duplicate title check.
    heading = candidate.splitlines()[0].strip().lower()

    if heading in previous_questions.lower():
        print("Duplicate question detected.")
        continue

    # Compile and execute Java program in a temporary directory.
    class_match = re.search(
        r"\bpublic\s+class\s+([A-Za-z_$][\w$]*)",
        java_code
    )

    if not class_match:
        class_match = re.search(
            r"\bclass\s+([A-Za-z_$][\w$]*)",
            java_code
        )

    if not class_match:
        print("Could not identify Java class.")
        continue

    class_name = class_match.group(1)

    with tempfile.TemporaryDirectory() as java_temp:

        java_file = Path(java_temp) / f"{class_name}.java"

        java_file.write_text(java_code, encoding="utf-8")

        compilation = subprocess.run(
            ["javac", str(java_file)],
            capture_output=True,
            text=True,
            timeout=30
        )

        if compilation.returncode != 0:
            print("Java compilation failed:")
            print(compilation.stderr)
            continue

        execution = subprocess.run(
            ["java", "-cp", java_temp, class_name],
            capture_output=True,
            text=True,
            timeout=10
        )

        if execution.returncode != 0:
            print("Java execution failed:")
            print(execution.stderr)
            continue

        if not execution.stdout.strip():
            print("Java program produced no output.")
            continue

        print("\nJava compilation: PASSED")
        print("Java execution: PASSED")
        print("Program output:")
        print(execution.stdout.strip())

    new_question = candidate
    break


if new_question is None:
    raise SystemExit(
        "\nNo valid question generated. Nothing was committed or pushed."
    )


# =============== SAVE QUESTION ===============

with OUTPUT_FILE.open("w", encoding="utf-8") as file:

    if previous_questions:
        file.write(previous_questions + "\n\n---\n\n")

    file.write(new_question + "\n")

print("\n===== VALIDATED QUESTION =====")
print(new_question)


# =============== CREATE FEATURE BRANCH ===============

run([
    "git", "checkout",
    "-b",
    BRANCH
])


# =============== COMMIT ===============

topic_match = re.search(
    r"(?m)^\*\*Topic:\*\*\s*(.+)$",
    new_question
)

topic = topic_match.group(1).strip() if topic_match else "Java"

topic = re.sub(r"[^a-zA-Z0-9+# ]", "", topic)
topic = topic[:60].strip()

commit_message = f"Add Java interview question on {topic}"

run(["git", "add", str(OUTPUT_FILE)])

if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode == 0:
    raise SystemExit("No changes to commit.")

run(["git", "commit", "-m", commit_message])


# =============== PUSH ===============

run([
    "git", "push",
    "-u", "origin",
    BRANCH
])


# =============== CREATE PR ===============

pr_created = False

for attempt in range(1, 4):

    print(f"\nCreating PR... Attempt {attempt}/3")

    result = subprocess.run(
        [
            "gh", "pr", "create",
            "--base", "main",
            "--head", BRANCH,
            "--title", commit_message,
            "--body",
            "Added one validated Java interview question with a complete solution, explanation and complexity analysis."
        ],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        print(result.stdout)
        pr_created = True
        break

    existing = subprocess.run(
        [
            "gh", "pr", "list",
            "--head", BRANCH,
            "--json", "url",
            "--jq", ".[0].url"
        ],
        capture_output=True,
        text=True
    )

    if existing.returncode == 0 and existing.stdout.strip():
        print("PR already exists:", existing.stdout.strip())
        pr_created = True
        break

    print(result.stderr)

    if attempt < 3:
        time.sleep(5 * attempt)

if not pr_created:
    raise SystemExit(
        "PR creation failed. The commit and push have already happened."
    )


# =============== MERGE ===============

run([
    "gh", "pr", "merge",
    BRANCH,
    "--merge",
    "--delete-branch"
])


print("\n======================================")
print(" JAVA QUESTION SUCCESSFULLY PUBLISHED")
print("======================================")
print("Question number:", question_number)
print("File:", OUTPUT_FILE)
print("Commit:", commit_message)
print("======================================")
