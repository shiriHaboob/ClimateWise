# Release a tested version

A owns infrastructure, deployment, permissions and recovery. C provides the independent engine. D owns the client code and verifies the release. Anyone can merge a passing PR independently of a deployment.

## A · configure once

1. Complete [main protection](merge.md). From a harmless PR verify the check first blocks a missing test declaration and then permits the same contributor to merge after a valid run. Confirm all four personal Git folders can open the course notebook.
2. Check the successful main workflow. Its artifact contains source.zip and REVISION.txt. Confirm the revision equals the chosen main commit. For a rehearsal, inspect the archive and compare the file list with the commit.
3. Confirm access to the course Databricks Apps option. Confirm the app can read its chosen source and the required saved tables, and the intended staff accounts can open it. Keep credentials, table locations and the actual app URL out of this public repository.
4. Privately record the approved runtime, pinned dependencies, source location, table versions, configuration and previous working version. Use the [official deployment instructions](https://docs.databricks.com/aws/en/dev-tools/databricks-apps/deploy) for options supported by the course account.

## D · hand off the app

- Supply an actual runnable entry point, launch configuration, pinned packages and expected input/output. The starter includes an interactive notebook, a display helper and the brief for the app. The brief by itself cannot be deployed.
- Make shared package imports available from the release root. Test the launch configuration in the workspace. Include the data selection rule and any sampling rationale.
- Give A a candidate commit and the expected results of a success case, budget change, rejected substitute and empty search. Keep any real examples private.

## A · deploy and repeat for planned releases

1. Use the passing main revision with the matching configuration and data snapshot. Update a clean release Git folder in Databricks, verifying the exact revision before deployment. Never point the app at a teammate's changing feature branch.
2. Open the course app in Databricks Apps, select the prepared workspace source directory containing the entry point and dependencies and deploy. Inspect the startup status and logs. If the workspace supports a Git source, pin the verified commit. Use only the method allowed by the course account.
3. Open the link yourself. Share it and the revision with B and D privately. GitHub prepares a source archive automatically. Deployment is a separate manual step.

## D · test the published link

- Open the app with access similar to the course staff. Confirm there is no need to run code.
- Compare the app with the notebook on the same data subset, input, settings and seed. Check the ordered listings, costs, scores, backup choices and explanations. Run the notebook separately on all eligible data.
- Use a smaller budget, decline an alternative, then reproduce the first search. Check an empty result and a weather interruption on consecutive days. Record expected versus observed output, elapsed time and pass or fail.
- Retest every new deployment and record the revision. A confirms the stable revision with B before recording. B captures both clients for the video.

## When something breaks

D reports the failed step and revision to A. A pauses the rollout, restores the prior compatible source, configuration and data versions and sends B and D the recovered revision. For a first deployment with no previous release, keep it unavailable to staff until fixed. D reruns the acceptance cases. Fix main with a change or revert PR.

Use a private release log with one row per attempt. Record time, commit, data version, runtime, previous working revision, deployer, tester, result, failure and retest outcome. A green PR alone does not demonstrate a working deployment.
