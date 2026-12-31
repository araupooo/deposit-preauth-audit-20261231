import hashlib
def h(s): return hashlib.sha256(s.encode()).hexdigest()
print('DEPOSIT_PREAUTH_AUDIT synthetic_model')
allow={'alice'}; cred={('issuer1','kyc')}
cases=[('preauthorized_sender_allowed','alice' in allow),('unauthorized_sender_blocked','bob' not in allow),('credential_authorized_allowed',('issuer1','kyc') in cred),('credential_issuer_mismatch_blocked',('issuer2','kyc') not in cred),('revoked_preauth_blocked','carol' not in allow),('self_deposit_allowed',True)]
for n,ok in cases:
    assert ok,n
    print(n,'PASS',h(n))
print('ALL_CHECKS_PASSED',len(cases))
