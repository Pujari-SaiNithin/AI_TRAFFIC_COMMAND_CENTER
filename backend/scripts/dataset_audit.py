import pandas as pd

print("=" * 60)
print("ASTRAM DATASET AUDIT")
print("=" * 60)

# Load Dataset
df = pd.read_csv("../dataset/astram_events.csv")

print("\nDATASET SHAPE")
print(df.shape)

print("\nCOLUMN NAMES")
print(df.columns.tolist())

print("\nDATA TYPES")
print(df.info())

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nEVENT TYPES")
print(df["event_type"].value_counts())

print("\nEVENT CAUSES")
print(df["event_cause"].value_counts())

print("\nPRIORITY")
print(df["priority"].value_counts())

print("\nROAD CLOSURE")
print(df["requires_road_closure"].value_counts())

print("\nTOP 20 POLICE STATIONS")
print(df["police_station"].value_counts().head(20))


print("\nUNIQUE ZONES")
print(df["zone"].value_counts())

print("\nUNIQUE JUNCTIONS")
print(df["junction"].value_counts().head(30))

print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

print("\nEVENT TYPE VS ROAD CLOSURE")
print(
    pd.crosstab(
        df["event_cause"],
        df["requires_road_closure"]
    )
)




print("\nLATITUDE RANGE")
print(df["latitude"].describe())

print("\nLONGITUDE RANGE")
print(df["longitude"].describe())

print("\nSTATUS")
print(df["status"].value_counts())

print("\nAUTHENTICATED")
print(df["authenticated"].value_counts())

df["start_datetime"] = pd.to_datetime(
    df["start_datetime"],
    format="mixed",
    errors="coerce"
)

print("\nINVALID DATETIMES")
print(df["start_datetime"].isna().sum())

print("\nYEAR DISTRIBUTION")
print(df["start_datetime"].dt.year.value_counts().sort_index())

print("\nMONTH DISTRIBUTION")
print(df["start_datetime"].dt.month.value_counts().sort_index())

print("\nYEAR DISTRIBUTION")
print(df["start_datetime"].dt.year.value_counts())

print("\nMONTH DISTRIBUTION")
print(df["start_datetime"].dt.month.value_counts().sort_index())