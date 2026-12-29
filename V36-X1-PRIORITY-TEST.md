# V36 — X1 priority lane (test only)

Base: V35.4 archive blob 224acaf22cec281b4b17ae5aa93d35af97d38c99; production remains unchanged.

Reserve fourth HTTP poll slot for newly queued combat actions; release triggers queued action dispatch. Routine polling is still 50 ms. Damage and acknowledgement remain server-authoritative. Pending actions continue to be retransmitted by ordinary polls. No changes to accounts or DB.

Tests: patched JS syntax checked, deterministic mocked request test for three routine slots, immediate fourth shot, saturation, queued gel on release, ack and no microtask spin. Real two-player browser/Render and packet-loss tests still required. No production deployment. WebSocket not implemented by this patch.
