# CS411 Spring 2027 · Lab 11: The Self Healing Cluster

Starter template: https://github.com/cwillpinto/cs411-spring2027-lab11-the-self-healing-cluster

Read the included handout. The supplied HTTP service is nginx, which returns HTTP 200 at `/`. Repair the Deployment and Service manifests in `k8s/`: three replicas, matching selectors, readiness and liveness probes.

```sh
python -m pip install -r requirements.txt
python verify_manifests.py
kubectl apply -f k8s/
kubectl rollout status deployment/cs411-web
kubectl get pods -l app=cs411-web -o wide
kubectl get endpoints cs411-web
```

After all three pods are Ready, delete one named pod, watch the replacement, and record endpoint continuity as instructed in the handout. The unchanged starter is syntactically valid but fails the offline structural checks. Cluster access is needed for live failure-injection evidence.

## Work in your own GitHub repository

The instructor starter is an upstream source. Keep your completed work in a repository under your own GitHub account, then submit the repository URL and the evidence listed in the assignment handout through Blackboard.

If Blackboard links a template repository, choose **Use this template**, create the new repository under your account, and clone that new repository. Check `git remote -v` before pushing; `origin` must be your repository.

For a direct clone, first create an empty repository under your account. Replace the placeholders below with the starter link supplied in Blackboard and your own empty repository URL:

```sh
git clone https://github.com/cwillpinto/cs411-spring2027-lab11-the-self-healing-cluster
cd <cloned-directory>
git remote rename origin upstream
git remote add origin <your-empty-repository-url>
git remote -v
git push -u origin HEAD
```

Commit and push your completed work to your own `origin`. Do not push to the instructor's upstream repository. Use the exact submission files and verification commands in the assignment handout.
