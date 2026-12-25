"""Trust is not supplied by the writer's JSON. No native attestation adapter is available."""
import json
import hashlib
import re
import shutil
import subprocess
from pathlib import Path

NOT_REVIEWED = 'NOT_REVIEWED'
DECLARED_ONLY = 'DECLARED_ONLY'
SIGNED_HUMAN = 'SIGNED_HUMAN'
HOST_OBSERVED = 'HOST_OBSERVED'
UNVERIFIED = 'UNVERIFIED'
VERIFIED_NATIVE = 'VERIFIED_NATIVE'  # Reserved for a verifiable host attestation.


def assurance(folder, report):
    if report is None:
        return UNVERIFIED
    if report['mode']!='human':
        return DECLARED_ONLY
    principal = report['reviewer']
    allowed = Path.home()/'.seo-social'/'allowed_signers'
    sig = folder/'independent.json.sig'
    exe = shutil.which('ssh-keygen')
    if not (exe and re.fullmatch(r'[\w.@-]+',principal) and allowed.is_file()
            and not allowed.is_symlink() and sig.is_file() and not sig.is_symlink()
            and folder.resolve() not in allowed.resolve().parents):
        return DECLARED_ONLY
    try:
        body = (folder/'independent.json').read_bytes()
        if json.loads(body.decode('utf-8-sig')) != report:
            return DECLARED_ONLY
        result = subprocess.run([exe,'-Y','verify','-f',str(allowed),'-I',principal,
                                 '-n','seo-social-review','-s',str(sig)],
                                input=body, capture_output=True, timeout=10)
    except (OSError,subprocess.TimeoutExpired):
        return DECLARED_ONLY
    return SIGNED_HUMAN if result.returncode==0 else DECLARED_ONLY

def host_handoff(report,raw,reply):
    """Check correspondence only. The live orchestrator, not this function,
    must witness creation and return of the separate native worker.
    A dishonest orchestrator can fabricate both channels.
    """
    if not reply or report['mode']!='native':
        return False
    fields=reply.strip().split()
    if len(fields)!=3:
        return False
    reviewer,nonce,digest=fields
    return (reviewer==report['reviewer'] and bool(re.fullmatch('[a-f0-9]{64}',nonce))
            and hashlib.sha256(nonce.encode('ascii')).hexdigest()==report.get('return_commitment')
            and hashlib.sha256(raw).hexdigest()==digest)
