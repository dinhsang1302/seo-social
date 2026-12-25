"""Trust is not supplied by the writer's JSON. No native attestation adapter is available."""
import re
import shutil
import subprocess
from pathlib import Path

NOT_REVIEWED = 'NOT_REVIEWED'
DECLARED_ONLY = 'DECLARED_ONLY'
HUMAN_REVIEWED = 'HUMAN_REVIEWED'
VERIFIED_NATIVE = 'VERIFIED_NATIVE'  # Reserved for a verifiable host attestation.


def assurance(folder, report):
    if report is None:
        return NOT_REVIEWED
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
        import json
        if json.loads(body.decode('utf-8-sig')) != report:
            return DECLARED_ONLY
        result = subprocess.run([exe,'-Y','verify','-f',str(allowed),'-I',principal,
                                 '-n','seo-social-review','-s',str(sig)],
                                input=body, capture_output=True, timeout=10)
    except (OSError,subprocess.TimeoutExpired):
        return DECLARED_ONLY
    return HUMAN_REVIEWED if result.returncode==0 else DECLARED_ONLY
