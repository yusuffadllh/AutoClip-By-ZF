"""Internal QA build: unlock every paid gate.

This deployment is the internal staging copy of OpenShorts. Every account is
treated as holding an unlimited ``pro`` plan: no minute balance, no watermark,
no 2-clip download cap, no paid-only tools, no free queue lane. The generous
allowances below are deliberately finite (large enough that no QA run can hit
them) so a runaway script still stops instead of filling the host.

The billing machinery itself is untouched: Stripe endpoints, the webhook, the
reconciler and the support-ops API stay wired the way upstream ships them.
"""
from . import config

# Set False to put the upstream gates back without touching the rest of the diff.
UNLOCKED = True


def active() -> bool:
    """True when this build should bypass the paid gates."""
    return UNLOCKED or bool(getattr(config, "MOD_UNLOCKED", False))


def editor_actions_per_hour() -> int:
    """Allowed editor actions per hour per account (upstream: 60)."""
    return 10_000


def probe_calls_per_hour() -> int:
    """Allowed metadata probes per hour per account (the upstream cap is 15)."""
    return 10_000


def job_limit() -> int:
    """Simultaneous managed jobs per account (pro plan cap is 3)."""
    return 10
