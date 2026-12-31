# Threat Model
Assets: inbound payment gating, preauthorization list, credential trust.
Threats: unauthorized sender bypass, stale preauth after revocation, credential issuer confusion, self-payment lockout.
Mitigations modelled: explicit allowlist, revocation check, issuer+type credential binding, self exception. Synthetic.
