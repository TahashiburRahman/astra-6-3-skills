# Field guide: rollback-compatibility-gate

A readable record can still be unsafe to write. Before: old profile reader ignores new timezone; old full-record save on nickname edit silently deletes it. After an explicitly verified gated rollback (old reads only while writes are blocked), timezone remains; if users require writes, use a forward patch instead. Disabling the new writer doesn't remove existing records, and restoring an older snapshot can discard later legitimate writes. Count that loss before weighing restore.
