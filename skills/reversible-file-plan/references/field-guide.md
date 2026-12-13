# Reversible file plan field guide

### Check names before ordering
Inventory all immediate entries, including symlinks and directories as occupied names. Confirm each source is an intended regular file. Treat Unicode-equivalent and case-folded conflicts conservatively even on permissive filesystems so a preview never promises portability it cannot prove.

### Branch on topology
A free target at the tail allows ordering a chain from tail to head. An unrelated occupied target stops the plan. A cycle or case-only move is outside this helper; do not simulate completion by guessing a temporary name. A changed inventory invalidates the preview until checked again.

### Recover only what happened
After a partial authorized run, record the successful moves and recheck identity and destination availability before planning their reversal. Stop if identity is uncertain or rollback would overwrite. Do not run the full reverse sequence against a partial ledger.
