"""Read-only documentation checks. No network, no secrets.
Checks: local Markdown links, YAML syntax, required core files, translation metadata.
Limits: does not judge factual, legal, ethical or translation accuracy."""
import os, re, sys
import yaml

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
REQUIRED = ["README.md", "MANIFESTO.md", "PROTECTION.md", "PRIVACY.md", "FINANCIAL.md",
            "AI-PROTOCOL.md", "GOVERNANCE.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md",
            "SECURITY.md", "FAQ.md", "ROADMAP.md", "DECISIONS.md", "PROJECT_STATUS.md"]
problems = []

for name in REQUIRED:
    if not os.path.isfile(os.path.join(ROOT, name)):
        problems.append(f"MISSING required file: {name}")

for d, dirs, files in os.walk(ROOT):
    dirs[:] = [x for x in dirs if x != ".git"]
    for f in files:
        p = os.path.join(d, f)
        rel = os.path.relpath(p, ROOT)
        if f.endswith(".md"):
            text = open(p, encoding="utf-8").read()
            for m in re.finditer(r"\]\(([^)\s]+)\)", text):
                u = m.group(1)
                if u.startswith(("http", "mailto:", "#")):
                    continue
                u = u.split("#")[0]
                if u and not os.path.exists(os.path.normpath(os.path.join(d, u))):
                    problems.append(f"BROKEN link in {rel}: {u}")
            if rel.replace("\\", "/").startswith("translations/tr/") and f != "README.md":
                head = "\n".join(text.splitlines()[:6])
                for key in ("Kaynak (esas metin)", "Kaynak revizyonu", "Çeviri durumu"):
                    if key not in head:
                        problems.append(f"TRANSLATION metadata '{key}' missing in {rel}")
        if f.endswith((".yml", ".yaml")):
            try:
                yaml.safe_load(open(p, encoding="utf-8"))
            except Exception as e:
                problems.append(f"YAML error in {rel}: {e}")

for p in problems:
    print(p)
print("problems:", len(problems))
sys.exit(1 if problems else 0)
