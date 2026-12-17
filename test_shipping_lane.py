!pip install requests
import requests
webhook_url = "YOUR_N8N_WEBHOOK_URL"
sensor_alert = {
    "mission_id": "ROV-2026-003",
    "depth_m": 1450,
    "cable_km_marker": 245.7,
    "water_pressure_bar": 146,
    "ocean_sector": "Sector-A",
    "signal_drop_percent": 85,
    "zone_type": "ACTIVE_SHIPPING_LANE",
    "sea_state": 2,
    "visibility_m": 15,
    "water_temperature_c": 12
}
response = requests.post(webhook_url, json=sensor_alert)
print("Test: ACTIVE SHIPPING LANE")
print("Status Code:", response.status_code)
print("Response:", response.text)
