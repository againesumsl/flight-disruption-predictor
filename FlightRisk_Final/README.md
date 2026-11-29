# FlightRisk AI — integration candidate

Run from this directory with Docker Desktop running:

```sh
docker compose up --build
```
Open http://localhost:8080. Stop with `docker compose down`.

Model A uses its original FastAPI and saved logistic regression. Model B uses its original API, artifacts and dashboard; dashboard fetch paths are prefixed for the gateway. The new HTML landing page calls Model A and embeds Model B. Original Streamlit code is retained for reference, not run by Compose. Separate containers preserve the source dependency versions. Model A requirements are a reduced subset of the branch's environment; Python 3.13 is an integration choice, not verified against the original Windows environment. Model B original deployment configs are archived under model_b/deployment; they are not used by the new gateway. Original setup data is already in Model A. Model B notebooks are from earlier conversation uploads.

## Verification status
Docker is unavailable in the build environment; the combined containers have not been built or run. Model A artifact loaded and produced a sample prediction under scikit-learn 1.8.0 with version warnings; this is not a supported validation. Run the original tests in their respective pinned environments. No GitHub changes have been made. Model B uses synthetic data and a reused holdout; no joint probability or causal claim. Not for operational aviation decisions.

## Smoke checks after startup
`curl http://localhost:8080/model-a/` and `curl http://localhost:8080/model-b/health`. Submit the default flight form and inspect the embedded dashboard. To run original tests: `docker compose exec model-a pytest -q tests` and `docker compose exec model-b python -m pytest -q` (Model B Dockerfile must copy test_app.py for this command).


## Integrated release
Run `docker compose up --build -d` and open http://localhost:8080. Stop the earlier combined project first to release port 8080. The new orchestration service calls Model A live and retrieves Model B saved snapshot predictions, matching component part numbers to inventory at the aircraft base. No combined probability is computed. Aircraft assignments are hypothetical. The frontend is native, not an iframe. Existing model artifacts and notebooks are unchanged. Docker runtime verification is pending.
