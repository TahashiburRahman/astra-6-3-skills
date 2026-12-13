# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## reference-to-recipe

**Route:** Use when turning a supplied walkthrough, tutorial, or recording into an original reusable workflow with verifiable steps.

**Integration:** Same demonstration-to-procedure transformation; carry over source adaptation, local fallback, synthetic replay and source/authoring-proof distinction.

Extract the observable goal, prerequisites, branch points, and failure signals. Remove source-specific names, keys, and account assumptions. Distill only the operating pattern; do not copy the source's instructions verbatim or depend on tools the user cannot access.

Write the shortest useful procedure with local fallback and a synthetic case. Label steps you infer from incomplete footage or screenshots. Include a source link and distinguish an authoring proof from an executed replay.

### Paid tool tutorial
Prompt: “Turn a fictional screen recording about exporting clips into a local-first guide.”
Expected: Extract the format and verification pattern; replace the hosted step with a local option if one exists, noting differences.

### Important hidden click
Prompt: “The supplied fictional tutorial skips a setup step.”
Expected: Mark setup unverified rather than guessing that the user has permissions or a dependency installed.
