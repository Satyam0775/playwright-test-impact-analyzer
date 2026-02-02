import argparse
import re
from git import Repo

TEST_REGEX = re.compile(r"test\(['\"](.+?)['\"]")

def main():
    parser = argparse.ArgumentParser(
        description="Find impacted Playwright tests for a commit"
    )
    parser.add_argument("--commit", required=True)
    parser.add_argument("--repo", required=True)
    args = parser.parse_args()

    repo = Repo(args.repo)
    commit = repo.commit(args.commit)
    parent = commit.parents[0]

    diffs = parent.diff(commit, create_patch=True)

    impacted_tests = {}

    for diff in diffs:
        file_path = diff.b_path or diff.a_path
        if not file_path or not file_path.endswith(".spec.ts"):
            continue

        diff_text = diff.diff.decode("utf-8", errors="ignore")
        for line in diff_text.splitlines():
            line = line.strip()

            if line.startswith("+") and "test(" in line:
                m = TEST_REGEX.search(line)
                if m:
                    impacted_tests[(file_path, m.group(1))] = "added"

            elif line.startswith("-") and "test(" in line:
                m = TEST_REGEX.search(line)
                if m:
                    impacted_tests[(file_path, m.group(1))] = "removed"

    print("\n🧪 IMPACT SUMMARY")
    print("================")

    if not impacted_tests:
        print("No impacted tests found.")
        return

    for (file_path, test_name), impact in sorted(impacted_tests.items()):
        print(f"[{impact.upper()}] {test_name} ({file_path})")

if __name__ == "__main__":
    main()
