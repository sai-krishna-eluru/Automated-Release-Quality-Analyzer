import yaml
from src.ado_client import get_builds, get_test_results, get_code_coverage
from src.metrics import calculate_pass_rate, calculate_coverage, evaluate_quality_gate

with open("config.yaml", "r") as f:
    config = yaml.safe_load(f)

org = config['organization']
project = config['project']
thresholds = config['thresholds']

# Fetch latest build
builds = get_builds(org, project)
latest_build = builds[0]
build_id = latest_build['id']

# Fetch test results
test_results = get_test_results(org, project, build_id)
total_tests = sum(r['totalTests'] for r in test_results)
passed_tests = sum(r['passedTests'] for r in test_results)

# Compute metrics
pass_rate = calculate_pass_rate(total_tests, passed_tests)
coverage_data = get_code_coverage(org, project, build_id)
coverage = calculate_coverage(coverage_data)

# Assume defects count fetched from work items (mocking for now)
defects = 0.3

# Evaluate gate
gate_pass = evaluate_quality_gate(pass_rate, coverage, defects, thresholds)

print(f"Pass Rate: {pass_rate:.2f}%")
print(f"Coverage: {coverage:.2f}%")
print(f"Defects per KLOC: {defects}")
print(f"Quality Gate: {'PASS' if gate_pass else 'FAIL'}")

if not gate_pass:
    exit(1)
