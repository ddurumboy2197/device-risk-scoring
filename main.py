def calculate_device_risk_score(device_data):
    """
    Calculate device risk score based on device data
    """
    # Device risk score formula: (0.3 * device_age) + (0.2 * device_os_version) + (0.2 * device_browser_type) + (0.3 * device_location)
    device_age = device_data['device_age']
    device_os_version = device_data['device_os_version']
    device_browser_type = device_data['device_browser_type']
    device_location = device_data['device_location']

    # Validate input data
    if not isinstance(device_age, (int, float)) or device_age < 0:
        raise ValueError("Device age must be a non-negative number")
    if not isinstance(device_os_version, str) or len(device_os_version) == 0:
        raise ValueError("Device OS version must be a non-empty string")
    if not isinstance(device_browser_type, str) or len(device_browser_type) == 0:
        raise ValueError("Device browser type must be a non-empty string")
    if not isinstance(device_location, str) or len(device_location) == 0:
        raise ValueError("Device location must be a non-empty string")

    # Calculate device risk score
    device_risk_score = (0.3 * device_age) + (0.2 * device_os_version.count('.') + 1) + (0.2 * ['Chrome', 'Firefox', 'Safari'].index(device_browser_type) + 1) + (0.3 * ['US', 'EU', 'APAC'].index(device_location) + 1)

    return device_risk_score
```

Kodni ishlatish uchun misol:

```python
device_data = {
    'device_age': 2,
    'device_os_version': '10.0.19041.1052',
    'device_browser_type': 'Chrome',
    'device_location': 'US'
}

risk_score = calculate_device_risk_score(device_data)
print(risk_score)
