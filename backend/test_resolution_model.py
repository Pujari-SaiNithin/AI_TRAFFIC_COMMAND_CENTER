import joblib

model = joblib.load(
    r"D:\AI_Traffic_Command_Center\models\resolution_model.pkl"
)

print(model)

print("\nFEATURES:\n")

print(
    model.feature_names_in_
)