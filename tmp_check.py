import yaml

with open(".github/workflows/ci.yml") as f:
    d = yaml.safe_load(f)

print("name:", d["name"])
print("jobs:", list(d["jobs"].keys()))
for job in d["jobs"].values():
    for step in job["steps"]:
        print(" step:", step.get("name") or step.get("uses") or step.get("run"))