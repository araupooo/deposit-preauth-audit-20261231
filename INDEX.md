# Index
| Case | Claim | Log line |
|---|---|---|
| preauthorized_sender_allowed | allowlist passes | logs/run.log:2 |
| unauthorized_sender_blocked | DepositAuth blocks | logs/run.log:3 |
| credential_authorized_allowed | issuer+type matches | logs/run.log:4 |
| credential_issuer_mismatch_blocked | wrong issuer blocked | logs/run.log:5 |
| revoked_preauth_blocked | revocation effective | logs/run.log:6 |
| self_deposit_allowed | self exception | logs/run.log:7 |
ALL_CHECKS_PASSED logs/run.log:8. Rerun python3 check_deposit.py; sha256sum -c MANIFEST.sha256.
