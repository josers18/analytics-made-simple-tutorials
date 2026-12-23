# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: When to Pick Llama, DeepSeek, or a Closed Model Instead (https://analyticsmadesimple.com/tutorials/when-to-pick-llama-deepseek-or-closed-model/)
# License: MIT

# A one-page chooser written as code. The rules mirror this post;
# change them to match what your own tests showed.
def choose(job):
    if job["data_must_stay_inside"] and not job["team_runs_servers"]:
        return "small open model on one machine, or keep the task manual"
    if job["data_must_stay_inside"]:
        return "open weights you host: GLM, DeepSeek, or Llama, after a test"
    if job["language"] in {"zh", "mixed zh/en"}:
        return "GLM (hosted)"
    if job["task"] == "polished English writing" and job["already_paid_tool"]:
        return "the closed model you already pay for"
    return "your current default, until a side-by-side test says otherwise"


jobs = {
    "patient records summary": dict(data_must_stay_inside=True, team_runs_servers=True,
                                    language="en", task="summary", already_paid_tool=True),
    "supplier spec extraction": dict(data_must_stay_inside=False, team_runs_servers=False,
                                     language="mixed zh/en", task="extraction", already_paid_tool=True),
    "investor update draft": dict(data_must_stay_inside=False, team_runs_servers=False,
                                  language="en", task="polished English writing", already_paid_tool=True),
}
for name, job in jobs.items():
    print(f"{name:26} -> {choose(job)}")
