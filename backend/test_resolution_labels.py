import joblib

target_encoder = joblib.load(
    r"D:\AI_Traffic_Command_Center\models\resolution_target_encoder.pkl"
)

print("\nCLASSES:\n")

print(
    target_encoder.classes_
)