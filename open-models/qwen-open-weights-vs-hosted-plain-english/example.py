# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Should you download Qwen or use Alibaba's hosted service? (https://analyticsmadesimple.com/tutorials/qwen-open-weights-vs-hosted-plain-english/)
# License: MIT

# Prices checked October 5, 2026; check the live pages before you budget.
HOSTED_IN = 0.425        # dollars per million input tokens (OpenRouter, Qwen3.8-27B)
HOSTED_OUT = 2.55        # dollars per million output tokens
INPUT_SHARE = 0.75       # reading forms: about three tokens in for every one out
GPU_PER_HOUR = 3.29      # one H100 80GB, on demand (Lambda)

hosted_per_million = HOSTED_IN * INPUT_SHARE + HOSTED_OUT * (1 - INPUT_SHARE)
gpu_per_day = GPU_PER_HOUR * 24
break_even = gpu_per_day / hosted_per_million

print(f"Hosted, blended: ${hosted_per_million:.2f} per million tokens")
print(f"Own GPU: ${gpu_per_day:.2f} per day, busy or idle")
print(f"Break-even: about {break_even:.0f} million tokens a day\n")
print(f"{'tokens a day':>14} | {'hosted':>9} | {'own GPU':>9}")
for millions in (1, 10, 50, 100, 200):
    print(f"{millions:>12}M | ${millions * hosted_per_million:>8.2f} | ${gpu_per_day:>8.2f}")
