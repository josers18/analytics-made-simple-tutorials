# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Open-weight vs open-source AI models: what a model license really allows (https://analyticsmadesimple.com/tutorials/open-weight-vs-open-source-vs-free/)
# License: MIT

# license_scan.py
# Fill from the PDF and the card this week. Not legal advice.
from datetime import date
scan = {
    "model_or_repo": "llama3.1:8b",
    "card_url": "",
    "license_url": "",
    "read_on": date.today().isoformat(),
    "weights_downloadable": True,            # sentence 1
    "license_name": "Llama 3.1 Community",   # Apache-2.0 / MIT / Community / NC
    "osi_approved_software_license": False,  # Apache/MIT/GPL on THIS artifact
    "training_code_public": False,           # sentence 2
    "training_data_or_disclosure": False,
    "field_of_use_or_aup": True,             # extra rules
    "user_cap": "700 million MAU clause, check current PDF",
    "host_in_the_middle": "playground Tuesday; local Thursday",
    "host_terms_url": "",
    "counsel_has_the_pack": False,           # sentence 3 is theirs
}
def hallway(s):
    if not s["weights_downloadable"]:
        return "Closed or hosted-only. Do not write open source."
    if s["field_of_use_or_aup"] or s["user_cap"]:
        return "Open weights with extra rules. Send the PDF."
    if not (s["training_code_public"] and s["training_data_or_disclosure"]):
        return "Open weights. Not the OSI AI bar."
    if s["osi_approved_software_license"]:
        return "Closer to open source. Still send the PDF."
    return "Recipe looks open; license name is still required on the slide."
print(hallway(scan))
print("Counsel pack:", scan["license_url"], scan["host_terms_url"] or "no host")
