# Offline structural checks; live recovery still requires a cluster.
from pathlib import Path
import yaml

items = [yaml.safe_load(path.read_text(encoding="utf-8")) for path in sorted(Path("k8s").glob("*.yaml"))]
deployment = next(x for x in items if x["kind"] == "Deployment")
service = next(x for x in items if x["kind"] == "Service")
spec = deployment["spec"]
container = spec["template"]["spec"]["containers"][0]
pod_labels = spec["template"]["metadata"]["labels"]
checks = {
    "three desired replicas": spec.get("replicas") == 3,
    "deployment selects its pods": all(pod_labels.get(k) == v for k, v in spec["selector"]["matchLabels"].items()),
    "service selects deployment pods": all(pod_labels.get(k) == v for k, v in service["spec"]["selector"].items()),
    "readiness GET /": container.get("readinessProbe", {}).get("httpGet", {}).get("path") == "/",
    "liveness GET /": container.get("livenessProbe", {}).get("httpGet", {}).get("path") == "/",
}
for label, ok in checks.items():
    print(f"{'PASS' if ok else 'FAIL'} {label}")
if not all(checks.values()):
    raise SystemExit(1)
