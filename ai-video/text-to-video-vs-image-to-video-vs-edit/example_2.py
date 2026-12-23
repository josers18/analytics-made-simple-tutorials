# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to choose between text-to-video, image-to-video, and AI video editing (https://analyticsmadesimple.com/tutorials/text-to-video-vs-image-to-video-vs-edit/)
# License: MIT

# Send one approved still image and a motion brief to Runway, wait, and save the video.
# Needs a Runway developer API key in the RUNWAY_API_KEY environment variable.
import json, os, sys, time, urllib.request

KEY = os.environ.get("RUNWAY_API_KEY")
if not KEY:
    sys.exit("Set RUNWAY_API_KEY first (from the Runway developer portal). Nothing was sent.")

API = "https://api.dev.runwayml.com/v1"
HEADERS = {"Authorization": f"Bearer {KEY}", "X-Runway-Version": "2024-11-06",
           "Content-Type": "application/json"}


def call(method, path, body=None):
    data = json.dumps(body).encode() if body else None
    req = urllib.request.Request(API + path, data=data, method=method, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


task = call("POST", "/image_to_video", {
    "model": "gen4_turbo",
    "promptImage": "https://example.com/approved-mug.jpg",  # your approved still, as an HTTPS link
    "promptText": "Slow push in toward the mug. Steam rises. The logo stays still.",
    "ratio": "1280:720",
    "duration": 5,
})
print("Task started:", task["id"])

while True:
    time.sleep(10)
    status = call("GET", f"/tasks/{task['id']}")
    print("Status:", status["status"])
    if status["status"] == "SUCCEEDED":
        urllib.request.urlretrieve(status["output"][0], "shot.mp4")
        print("Saved shot.mp4")
        break
    if status["status"] in ("FAILED", "CANCELLED"):
        print("Failed:", status.get("failure"))
        break
