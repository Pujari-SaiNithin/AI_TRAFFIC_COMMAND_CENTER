import joblib

encoder = joblib.load(
    r"D:\AI_Traffic_Command_Center\models\congestion_target_encoder_v2.pkl"
)

print("\nCLASSES:\n")
print(encoder.classes_)