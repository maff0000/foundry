# Orchestrator installation (root-first)

For internal development with FOUNDRY and ForgeV2 on **any compatible development machine** (FND-070). No named machine, separate account, account switch, sudoers rule, extra credential, remote orchestration or optional service is required. Not for customer or production installations, and not on a machine that also runs live services or holds customer data without explicit approval (see the [build-host governance standard](../standards/build-host-governance.md)).

## What the machine needs

- A root session, with its existing Claude subscription login and GitHub login.
- Git, Python 3, and ForgeV2 installed as its `INSTALL.md` describes (bubblewrap, socat, the root-owned Claude binary, the approved gitleaks build, the engine checkout).
- A project directory outside root’s home and outside the engine installation, holding sibling `main` and `worktrees` directories.

## Set up

1. Inspect what already exists and overwrite nothing unread. Take a reviewed FOUNDRY revision. Copy its `ORCHESTRATOR.md` into an empty working directory for the Orchestrator and record the source commit and checksum there. Beside it, write a short `CLAUDE.md` router that says to read `./ORCHESTRATOR.md` and names the GitHub account, FOUNDRY, and the restricted records repository, branch and project register (`ORCHESTRATOR.md` sections 3 and 4). Keep no project notes or memory in it: GitHub is the only project memory.
2. Start the Orchestrator as root in that directory, with automatic project memory disabled, so that the router loads `ORCHESTRATOR.md`. Run the fresh-session recovery test of the [project continuity standard](../standards/project-continuity.md): it recovers the project from GitHub or reports `BLOCKED` (FND-069).
3. Start each PL from the Orchestrator exactly as ForgeV2’s `plugin/ORCHESTRATOR.md` documents for the root profile.

## Smoke test

Run one synthetic Work Order on a disposable repository with no customer data and `PUSH: no`. Pass means: the PL started, the four specialist roles ran sandboxed, the ledger records the root override and each role’s result, and the report names the candidate. Anything else is BLOCKED.

## Limits

One operating-system identity is not technical separation between agents. Root-written records are not tamper-proof, and a root process can change the installed engine. The specialist sandbox is the only technical restriction; a specialist can read everything root can outside root’s home, Claude configuration and ForgeV2 state. Specialist processes still use the shared Claude configuration: writes to it are measured, not isolated (FND-073). The root profile is not verified on a machine until its smoke test and the sandbox check have passed there.
