# Patent Workflow Adoption Monitor — private cloud

Restored from ../patent-workflow-adoption-monitor on 2026-10-23.
The original Python server continues at http://127.0.0.1:4174/.

This cloud edition retains the seven views, all cohort and date filters, metric details, journey dialogs, simulated roles, and CSV/JSON exports. analytics.mjs is a JavaScript port of the verified Python analytical layer, with compensated floating-point summation. The frozen fixture is embedded only in the server module, never exposed as a static asset. The build validates the original database and workforce hashes; the Worker verifies its bundled fixture hash before use. All underlying records are synthetic.

Commands:
- `python3 prepare.py` regenerates the server fixture and 39 parity cases from the adjacent original dashboard.
- `node validate.mjs` compares every report field across those cases.
- `node build.mjs` builds the self-contained Worker.
- `node preview.mjs` runs the cloud-compatible preview on port 4175.

The reporting window remains June 26–October 23, 2026. Access control is provided by owner-private Sites hosting; the simulated role selector is not authorization. No live agency connections or recurring updates are configured.
