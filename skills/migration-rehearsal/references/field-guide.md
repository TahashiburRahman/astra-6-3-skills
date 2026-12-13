# Field guide: migration-rehearsal

Pick interruption at the first irreversible boundary with durable progress, not while the migration is still reading. Before: a two-chunk backfill commits chunk one but loses its checkpoint; retry duplicates derived rows. After: retry uses stable keys with idempotent writes; one derived row per eligible ID and identical values after a retry. Restore a snapshot and read it through the previous app, not just a tool success message. Empty-table runs hide skew and duplicates. Don't presume writes stopped during a planned restore.
