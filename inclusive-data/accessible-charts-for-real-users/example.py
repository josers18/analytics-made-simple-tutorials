# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to design accessible charts that everyone can read (https://analyticsmadesimple.com/tutorials/accessible-charts-for-real-users/)
# License: MIT

# Conceptual: plot three cohorts with linestyle + marker, not color alone
import matplotlib.pyplot as plt

weeks = list(range(1, 9))
free =  [12, 14, 15, 16, 17, 18, 18, 19]
paid =  [28, 29, 30, 31, 32, 33, 34, 34]
ent =   [22, 21, 20, 21, 22, 24, 25, 26]

fig, ax = plt.subplots()
ax.plot(weeks, free, linestyle="-",  marker="o", label="Free trial")
ax.plot(weeks, paid, linestyle="--", marker="s", label="Paid self-serve")
ax.plot(weeks, ent,  linestyle=":",  marker="^", label="Enterprise")
ax.set_xlabel("Week")
ax.set_ylabel("Adoption rate (%)")
ax.set_title("Enterprise adoption still below paid self-serve")
ax.legend()
for y, name in [(free[-1], "Free"), (paid[-1], "Paid"), (ent[-1], "Ent")]:
    ax.annotate(f"{y}%", (weeks[-1], y))
plt.show()
