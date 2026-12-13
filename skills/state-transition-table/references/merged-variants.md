# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## archive-soft-delete-lifecycle

**Route:** Use when designing reversible archive behavior and eventual deletion for software records.

**Integration:** Archive, restore and purge form a lifecycle transition case; keep visibility, retention, and irreversible purge guards.

1. Map active, archived, restored and purged states including links, search visibility and permissions.
2. Specify restore conflict behavior and distinguish user-accessible history from backups.
3. Make permanent deletion separate, explicit and governed by the product's retention requirements.

### Example 1
Prompt: Restore an archived label whose name was reused
Expected: Resolve the conflict without stealing the active label.

### Example 2
Prompt: Search excludes old projects
Expected: Make archived results an explicit view rather than silently hiding them everywhere.

## interactive-upgrade-state

**Route:** Use when building an application update flow that must survive interruption.

**Integration:** Stage/activate/recover is an explicit guarded state machine; retain restart, previous known-good state and disk headroom example.

1. Separate download, verification, staging, activation and cleanup; show which boundary is restart-safe.
2. Keep prior healthy state until new state can activate or recover under the documented policy.
3. Explain disk constraints, interruption behavior and user-visible messages; never silently claim success before activation.

### Example 1
Prompt: Power is cut after staging
Expected: Resume or discard staging without damaging the active version.

### Example 2
Prompt: New version starts but migration fails
Expected: Show recovery state and preserve actionable diagnostics.
