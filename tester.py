from analysis.incident_detection import detect_incidents
from analysis.lataency_distribution import analyser

min_val, max_val, p50, p95, p99 = analyser(
    "../the_void/data/latancy/ping.csv", "../the_void/data/latancy/modified_ping.csv"
)

detect_incidents(
    "../the_void/data/latancy/modified_ping.csv",
    "../the_void/data/latancy/incidents.csv",
)

print("min_val: ", min_val)
print("max_val: ", max_val)
print("p50: ", p50)
print("p95: ", p95)
print("p99: ", p99)
