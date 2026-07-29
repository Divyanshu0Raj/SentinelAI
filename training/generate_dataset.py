import random
import pandas as pd


ROWS = []

for _ in range(1000):

    fire = round(random.uniform(0, 1), 2)
    smoke = round(random.uniform(0, 1), 2)
    flood = round(random.uniform(0, 1), 2)
    building = round(random.uniform(0, 1), 2)
    road = round(random.uniform(0, 1), 2)
    vehicles = round(random.uniform(0, 1), 2)
    people = round(random.uniform(0, 1), 2)
    trees = round(random.uniform(0, 1), 2)
    collapsed = round(random.uniform(0, 1), 2)

    if fire > 0.7 and smoke > 0.7 and collapsed > 0.6:
        severity = "High"

    elif flood > 0.8 and people > 0.5:
        severity = "High"

    elif fire > 0.4 or smoke > 0.4:
        severity = "Medium"

    else:
        severity = "Low"

    ROWS.append([
        fire,
        smoke,
        flood,
        building,
        road,
        vehicles,
        people,
        trees,
        collapsed,
        severity
    ])

df = pd.DataFrame(
    ROWS,
    columns=[
        "fire",
        "smoke",
        "flood",
        "building",
        "road",
        "vehicles",
        "people",
        "trees",
        "collapsed_structure",
        "severity"
    ]
)

df.to_csv(
    "dataset/disaster_dataset.csv",
    index=False
)

print("Dataset Generated Successfully")