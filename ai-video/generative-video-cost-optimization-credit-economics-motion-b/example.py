# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to budget for AI video generation without overspending (https://analyticsmadesimple.com/tutorials/generative-video-cost-optimization-credit-economics-motion-brush/)
# License: MIT

# Compare two ways to budget an AI video project.
# Credit prices per second are from Runway's API pricing page, as of October 3, 2026
# ($0.01 per credit). The project plan and try counts are made up for practice.
DOLLARS_PER_CREDIT = 0.01
CREDITS_PER_SECOND = {
    "wan3 480p": 5,
    "wan3 1080p": 20,
    "veo3.1_fast": 15,
    "veo3.1": 40,
}

shots = 10          # finished shots you need
seconds = 5         # length of each finished shot
tries = 6           # tries per shot until the motion is right


def cost(model, n_seconds, n_tries):
    return CREDITS_PER_SECOND[model] * n_seconds * n_tries * DOLLARS_PER_CREDIT * shots


# Plan 1: every try at final quality.
all_final = cost("veo3.1", seconds, tries)

# Plan 2: find the motion with cheap, short drafts, then make one or two final takes.
drafts = cost("wan3 480p", 3, tries)
finals = cost("veo3.1", seconds, 2)
draft_first = drafts + finals

print(f"Every try at final quality: ${all_final:,.2f}")
print(f"Cheap drafts, then 2 finals: ${draft_first:,.2f}  (drafts ${drafts:,.2f}, finals ${finals:,.2f})")
print(f"Difference: ${all_final - draft_first:,.2f}")
