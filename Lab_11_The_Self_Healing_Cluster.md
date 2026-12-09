# Lab 11: The Self Healing Cluster

**CS 411: Computing Paradigms - Spring 2027**  
**Week 14: April 12-18, 2027**  
**Due:** April 18, 2027  
**Value:** 100 points

**Starter repository:** [Open the Spring 2027 starter](https://github.com/cwillpinto/cs411-spring2027-lab11-the-self-healing-cluster)

## Purpose

Deploy the included nginx HTTP service to Kubernetes with a Deployment and Service. Delete one pod, observe reconciliation, and show that the stable Service continues to route to Ready replacements.

## Learning objectives

- Separate desired from observed state
- Trace Deployment and Service controllers
- Verify self-healing after pod failure

## Before you begin

1. Review the Week 14 slide deck and assigned VoiceThread or reading.
2. Create your own repository from the Spring 2027 template linked in Blackboard. It contains intentionally broken selector/replica/probe settings and an offline manifest verifier.
3. Install the verifier dependency with `python -m pip install -r requirements.txt`, then run `python verify_manifests.py` before editing. Save the initial failures in `Lab11_Terminal.txt`. A Kubernetes cluster is required for the later deployment and failure-injection evidence.

## Part A Repair the manifests (30 points)

Diagnose the included broken YAML.

- In `Lab11_Analysis.md` or PDF, identify why the starter Service has no endpoints and why one pod does not meet the desired availability target.
- Set three desired replicas and make the Service selector match the Deployment pod labels. Preserve the Deployment's own selector-to-template match.
- Add readiness and liveness HTTP probes on `/` port 80, with reasonable initial delays and intervals. Explain which probe removes an unready pod from Service routing and which can restart a stuck container.

## Part B Deploy (35 points)

Create the workload and stable endpoint.

- Run `python verify_manifests.py`, then `kubectl apply -f k8s/` in a lab cluster. Record the cluster context and namespace in `Lab11_Terminal.txt`.
- Run `kubectl rollout status deployment/cs411-web` and `kubectl get pods -l app=cs411-web -o wide` until all three replicas are Ready.
- Record `kubectl get service cs411-web` and `kubectl get endpoints cs411-web`. Port-forward the Service and verify HTTP 200 at `/`.

## Part C Failure injection (35 points)

Delete one serving pod during requests.

- In `Lab11_Before_After.txt`, capture the three Ready pod names, Service address, endpoints, and a successful request before failure.
- Delete one named serving pod with `kubectl delete pod <pod-name>`, then watch `kubectl get pods -l app=cs411-web -w` and `kubectl get endpoints cs411-web` until a replacement is Ready. Record the new pod name and endpoint set.
- Issue requests during recovery. Explain any failed requests using the changing Ready endpoint set. Distinguish the stable Service identity from the changing pod identities.

## Verification

- `python verify_manifests.py` passes all five offline checks.
- `kubectl apply -f k8s/` succeeds, and three Ready replicas appear.
- A deleted pod is replaced; the Service name/address remains stable and resumes routing to three Ready endpoints.

## What to submit

Submit your own repository URL and:

1. Your own repository URL (created from the Spring 2027 template).
2. `k8s/deployment.yaml` and `k8s/service.yaml` in that repository.
3. `Lab11_Before_After.txt` and `Lab11_Terminal.txt`.
4. `Lab11_Analysis.pdf` or `Lab11_Analysis.md`.

## Rubric

| Criterion | Points |
| --- | ---: |
| Manifest diagnosis | 20 |
| Deployment and Service correctness | 30 |
| Probe configuration | 15 |
| Failure-injection evidence | 25 |
| Controller explanation | 10 |
| **Total** | **100** |

## AI usage and academic integrity

Add an **AI Usage** section to the required analysis file. Name each tool and list the prompts or interactions that affected the work. If you did not use AI, write `AI Usage: None.` You must be able to explain and defend every submitted design and line of code.

## Late work

Late work may be accepted for up to three calendar days with a 25 percent deduction per day, following the course syllabus.
