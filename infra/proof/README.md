# PROOF LAYER
- Rebuild packet, SHA256(packet) == head, prev_hash == prev head, live = prev+1, ts after prev
- Tamper test 3527: temp 99.9C copy -> VERIFY FAILED, real chain ALL PASS
- Scar rule: gap != 600s is not hidden, it is logged. 3602 gap 2032s honest.
- Lock file: one writer only. Fixes two 1007s / two 1008s.
