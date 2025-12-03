import os, subprocess

# Simulate vulnerable Meta SDK runner behavior
COMMEND_BASE = "echo Running test for branch: "

# Pull simulated branch name from environment
BRANCH_NAME = os.getenv("GITHUB_REF_NAME", "main")

cmd = COMMEND_BASE + BRANCH_NAME
print(f"[DEBUG] Executing: {cmd}")

# UNSAFE execution
subprocess.call(cmd, shell=True)

# Print environment secret (for demo only)
print(f"[DEBUG] Dummy secret value: {os.getenv('DUMMY_SECRET')}")
