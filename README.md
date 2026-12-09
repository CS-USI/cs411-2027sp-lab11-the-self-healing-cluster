# CS411 Spring 2027 · Lab 11: The Self Healing Cluster

Read the included handout. The included HTTP service is nginx, which returns HTTP 200 at `/`. Repair the Deployment and Service manifests in `k8s/`: three replicas, matching selectors, readiness and liveness probes.

```sh
python -m pip install -r requirements.txt
python verify_manifests.py
kubectl apply -f k8s/
kubectl rollout status deployment/cs411-web
kubectl get pods -l app=cs411-web -o wide
kubectl get endpoints cs411-web
```

After all three pods are Ready, delete one named pod, watch the replacement, and record endpoint continuity as instructed in the handout. The unchanged starter is syntactically valid but fails the offline structural checks. Cluster access is needed for live failure-injection evidence.

## Getting your own copy

Make your own copy with **Use this template** (create it under your own account), clone it, and do all your work there. Before you push, run `git remote -v` and make sure `origin` is your repo, not this one.

No template button? Create an empty repo on your account and run:

```sh
git clone https://github.com/CS-USI/cs411-2027sp-lab11-the-self-healing-cluster.git
cd cs411-2027sp-lab11-the-self-healing-cluster
git remote rename origin upstream
git remote add origin <your-empty-repo-url>
git push -u origin HEAD
```

Submit your repo URL and everything the handout asks for on Blackboard.

