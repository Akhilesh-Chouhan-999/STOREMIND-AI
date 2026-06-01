import json

with open(
    "outputs/events/events.json",
    "r"
) as f:

    events = json.load(f)

xs = []
ys = []

for event in events:

    if event["eventType"] == "DETECTION":

        xs.append(event["x"])
        ys.append(event["y"])

print("MIN X:", min(xs))
print("MAX X:", max(xs))

print("MIN Y:", min(ys))
print("MAX Y:", max(ys))