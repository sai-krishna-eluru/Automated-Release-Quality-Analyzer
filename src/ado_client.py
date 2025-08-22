# ado_client.py
import random

def fetch_pipeline_data():
    """
    Returns mock pipeline/build data for testing purposes.
    """
    results = ["succeeded", "failed", "partiallySucceeded"]
    data = []
    for i in range(1, 21):  # 20 sample builds
        data.append({
            "id": i,
            "status": "completed",
            "result": random.choice(results)
        })
    return data
# ado_client.py
import random

def fetch_pipeline_data():
    """
    Returns mock pipeline/build data for testing purposes.
    """
    results = ["succeeded", "failed", "partiallySucceeded"]
    data = []
    for i in range(1, 21):  # 20 sample builds
        data.append({
            "id": i,
            "status": "completed",
            "result": random.choice(results)
        })
    return data
