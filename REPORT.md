# Deposit Authorization Audit

Primary sources: XRPL Deposit Authorization https://xrpl.org/docs/concepts/accounts/deposit-authorization , DepositPreauth transaction https://xrpl.org/docs/references/protocol/transactions/types/depositpreauth , deposit_authorized method https://xrpl.org/docs/references/http-websocket-apis/public-api-methods/account-methods/deposit_authorized .

Synthetic model checks: preauthorized sender allowed, unauthorized sender blocked when DepositAuth enabled, credential-based authorization, revocation removes access, self-deposit not blocked by own DepositAuth. Full SHA-256 hashes in log. No live funds or keys.
Rerun: python3 check_deposit.py
