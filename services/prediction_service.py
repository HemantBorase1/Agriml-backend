import joblib
from services.weather_service import get_weather

# Load model
model = joblib.load("model/organic_rf_model.pkl")
encoder = joblib.load("model/crop_label_encoder.pkl")

# 🔥 Static organic data (you can move to DB later)
CROP_DATA = {
    "potato": {
        "ideal_temp": (19, 33),
        "season": "June-July",
        "fertilizers": "Pressmud compost, Leaf compost, Farmyard manure",
        "pest": "Neem seed kernel extract, Light traps",
        "watering": "Every 2 days",
        "harvest_days": "84 days",
        "stages": "Seedling: 0-15, Vegetative: 16-35, Flowering: 36-55, Harvest: 56-90",
        "tips": [
            "Use disease-free seed tubers",
            "Avoid fresh manure before planting",
            "Earth up soil to protect tubers",
            "Maintain uniform moisture during tuber formation",
            "Harvest after vines dry for better storage"
        ]
    }
}

def generate_report(crop, city):
    temp = get_weather(city)
    crop_key = crop.lower()

    if crop_key not in CROP_DATA:
        return {"output": "Crop data not available"}

    data = CROP_DATA[crop_key]

    min_t, max_t = data["ideal_temp"]

    weather_status = (
        "Current weather is suitable for this crop."
        if min_t <= temp <= max_t
        else "Current weather is not ideal for this crop."
    )

    report = f"""
Weather Analysis
Current Temperature: {temp:.2f} °C

{weather_status}

Ideal Temperature Range: {min_t} °C – {max_t} °C

Organic Farming Path (Seed to Harvest)
Sowing Season: {data['season']}

Organic Fertilizers: {data['fertilizers']}

Pest Management: {data['pest']}

Watering Frequency: {data['watering']}

Harvest Duration: {data['harvest_days']}

Growth Stages: {data['stages']}

Additional Crop-Specific Tips
- {"\n- ".join(data['tips'])}
""".strip()

    return {
        "crop": crop,
        "city": city,
        "temperature": temp,
        "output": report
    }