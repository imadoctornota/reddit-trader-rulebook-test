"""Copy the v3 outputs into this repo and check nothing private is about to be pushed.

Usage (from the folder that holds reddit_ta_rules_v3.ipynb and outputs_ta_v3/):
    python path/to/reddit-trader-rulebook-test/prepare_repo.py [--src .]

It copies: the executed notebook, figures (*.png), CSVs, results.json and recording_brief.txt.
It never copies outputs_ta_v1/cache (prices). Then it scans every text file in the repo for
home-folder paths, e-mail addresses, your username and your computer's name, and for
placeholders that still need filling ([LINK], "replace with his exact wording").
Exit code 1 = something to fix before `git push`.
"""
import argparse, getpass, json, os, re, shutil, socket, sys

REPO = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument("--src", default=".", help="folder with reddit_ta_rules_v3.ipynb and outputs_ta_v3/")
args = ap.parse_args()
src = os.path.abspath(args.src)

# ---- copy ----
nb_src = os.path.join(src, "reddit_ta_rules_v3.ipynb")
if os.path.exists(nb_src) and os.path.abspath(nb_src) != os.path.join(REPO, "reddit_ta_rules_v3.ipynb"):
    nb = json.load(open(nb_src, encoding="utf-8"))
    nb.get("metadata", {}).pop("widgets", None)
    for c in nb["cells"]:
        c.get("metadata", {}).pop("ExecuteTime", None)
    json.dump(nb, open(os.path.join(REPO, "reddit_ta_rules_v3.ipynb"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("copied notebook")

out_src = os.path.join(src, "outputs_ta_v3")
out_dst = os.path.join(REPO, "outputs_ta_v3")
if os.path.isdir(out_src):
    os.makedirs(out_dst, exist_ok=True)
    n = 0
    for f in sorted(os.listdir(out_src)):
        p = os.path.join(out_src, f)
        if os.path.isfile(p) and (f.endswith((".png", ".csv")) or f in ("results.json", "recording_brief.txt")):
            shutil.copy2(p, os.path.join(out_dst, f)); n += 1
    print(f"copied {n} output files")
else:
    print(f"WARNING: {out_src} not found; outputs not copied")

# ---- privacy and placeholder check ----
user = getpass.getuser()
host = socket.gethostname().split(".")[0]
patterns = {
    "home path": re.compile(r"(/Users/[^/\s\"']+|/home/[^/\s\"']+|[A-Za-z]:\\\\?Users\\\\?[^\\\s\"']+)"),
    "e-mail": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
}
if len(user) >= 3:
    patterns["username"] = re.compile(re.escape(user), re.I)
if len(host) >= 3:
    patterns["computer name"] = re.compile(re.escape(host), re.I)
placeholders = re.compile(r"\[LINK\]|replace with his exact wording", re.I)

problems, todos = [], []
for root, dirs, files in os.walk(REPO):
    dirs[:] = [d for d in dirs if d not in (".git", ".ipynb_checkpoints", "__pycache__")]
    for f in files:
        if not f.endswith((".md", ".py", ".ipynb", ".txt", ".json", ".csv", ".gitignore")) and f != "LICENSE":
            continue
        p = os.path.join(root, f)
        rel = os.path.relpath(p, REPO)
        if rel == "prepare_repo.py":
            continue
        text = open(p, encoding="utf-8", errors="ignore").read()
        for name, rx in patterns.items():
            for m in set(rx.findall(text)):
                problems.append(f"{rel}: {name}: {m if isinstance(m, str) else m[0]}")
        if placeholders.search(text):
            todos.append(rel)

if todos:
    print("\nStill to fill in (links / his exact wording):")
    for t in sorted(set(todos)):
        print("  ", t)
if problems:
    print("\nPRIVACY CHECK FAILED:")
    for p in problems:
        print("  ", p)
    sys.exit(1)
print("\nprivacy check passed" + ("" if not todos else " (placeholders remain)"))
sys.exit(1 if todos else 0)
