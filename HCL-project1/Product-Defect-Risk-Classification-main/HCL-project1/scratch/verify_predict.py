import requests

payload = {
    'record': {
        'product_type': 'motor',
        'line_id': 'line_1',
        'shift': 'morning',
        'supplier_grade': 'A',
        'inspection_method': 'visual',
        'machine_temperature_c': 85.0,
        'vibration_mm_s': 3.5,
        'humidity_pct': 50.0,
        'pressure_bar': 6.0,
        'conveyor_speed_m_min': 30.0,
        'material_batch_age_days': 40.0,
        'operator_experience_months': 24,
        'maintenance_days_since': 20,
        'inspection_score': 80.0,
        'surface_roughness_um': 2.5
    }
}

r = requests.post('http://127.0.0.1:8000/predict', json=payload, timeout=10)
print('status', r.status_code)
print(r.json())
