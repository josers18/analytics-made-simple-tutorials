# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: DeepSeek thinking mode: why its step-by-step reasoning is not proof (https://analyticsmadesimple.com/tutorials/deepseek-thinking-mode-scratch-not-proof/)
# License: MIT

billed = 412_800
cogs = 397_526
returns = 14_280
cogs_recovered = 7_376

naive = (billed - cogs) / billed
net_rev = billed - returns
net_cogs = cogs - cogs_recovered
after = (net_rev - net_cogs) / net_rev

print(round(naive * 100, 1))
print(round(after * 100, 1))
