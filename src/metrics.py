def calculate_pass_rate(total_tests, passed_tests):
    return (passed_tests / total_tests) * 100 if total_tests > 0 else 0

def calculate_coverage(coverage_data):
    if coverage_data:
        return coverage_data[0]['modules'][0]['coverageStats'][0]['covered'] / coverage_data[0]['modules'][0]['coverageStats'][0]['total'] * 100
    return 0

def evaluate_quality_gate(pass_rate, coverage, defects, thresholds):
    return (
        pass_rate >= thresholds['pass_rate'] and
        coverage >= thresholds['coverage'] and
        defects <= thresholds['defects_per_kloc']
    )
