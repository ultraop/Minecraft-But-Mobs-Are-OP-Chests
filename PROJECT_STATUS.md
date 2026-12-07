# Project status

Version: **1.0.0-rc.1** | Status: **Release candidate** | Paper 26.3 / Java 25.

Implemented: persistent reusable mob chests, strength-scaled loot, 102 relics, configurable cinematic first reveal, discovery milestones, range and timeout guards, admin commands, automated build and prerelease publication.

Verification: [main CI](https://github.com/ultraop/Minecraft-But-Mobs-Are-OP-Chests/actions/workflows/build.yml?query=branch%3Amain). See the run for the exact commit; no test is certified merely by this document. Live multiplayer, real-client visuals, and crash/restart edge cases still require manual testing. External resource-pack redistribution permission is not confirmed.

Update this file and CHANGELOG.md whenever features, version, compatibility, tests or outstanding issues change.

The first RC build passed compilation, source guards, JAR checks and Paper smoke tests; release publication failed due to a filename mismatch. The workflow now computes the asset filename once; check the next run for publication status.
