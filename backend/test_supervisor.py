
from agentsphere.orchestrator.nodes import supervisor_router

# Test 1: Verification passed
state1 = {
    "verification_status": "passed",
    "revision_count": 0
}

# Test 2: Needs revision
state2 = {
    "verification_status": "needs_revision",
    "revision_count": 0
}

# Test 3: Maximum revisions reached
state3 = {
    "verification_status": "needs_revision",
    "revision_count": 2
}

print("Test 1:", supervisor_router(state1))
print("Test 2:", supervisor_router(state2))
print("Test 3:", supervisor_router(state3))
