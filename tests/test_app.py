from data_processor import analyze_quality_metrics

def test_metrics_empty():
    metrics = analyze_quality_metrics([])
    assert metrics["success_rate"] == 0
    assert metrics["failure_rate"] == 0
    print("Test passed!")

test_metrics_empty()
