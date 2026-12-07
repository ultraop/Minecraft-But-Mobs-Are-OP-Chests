# Minecraft But Mobs Are OP Chests

Server-side Paper plugin by **UltraOP** for Minecraft Java 26.3 / Java 25.

[![Build](https://github.com/ultraop/Minecraft-But-Mobs-Are-OP-Chests/actions/workflows/build.yml/badge.svg?branch=main)](https://github.com/ultraop/Minecraft-But-Mobs-Are-OP-Chests/actions/workflows/build.yml)

## Downloads

- [Plugin JAR — GitHub Releases](https://github.com/ultraop/Minecraft-But-Mobs-Are-OP-Chests/releases) (preview builds; check the release status).
- [GitHub Actions builds](https://github.com/ultraop/Minecraft-But-Mobs-Are-OP-Chests/actions/workflows/build.yml?query=branch%3Amain) — download the artifact ZIP from a successful run and extract the JAR.
- Companion resource pack: distributed separately until third-party redistribution permission is confirmed. Custom models require the matching pack; gameplay does not require a client-side mod.

## Installation

1. Install Paper 26.3 and Java 25.
2. Stop the server and back up your worlds and plugin configuration.
3. Copy the downloaded JAR into `plugins/`. Remove older MobChests JARs first.
4. Start the server. Run `/mobchests info` to verify the version and 102 custom weapon definitions.
5. Apply the matching resource pack to see custom models.

## Gameplay

- First right-click freezes a supported mob; second right-click animates and opens its chest.
- Loot is generated once and saved on the mob. Remaining items and slot positions persist across reopening; closing restores the mob's normal behavior.
- Remaining chest loot replaces native item drops after the chest has been used. Vanilla XP remains.
- 102 custom relic definitions (including GOD OF THUNDER and SUN'S GRACE). Loot pools vary by mob; Warden and dragon pools have special rules.
- Vanilla pitch animation is used; not all mob renderers show an identical opening pose.

## Commands

| Command | Purpose |
| --- | --- |
| `/mobchests info` | Version and weapon count |
| `/mobchests status` | Supported mobs and status |
| `/mobchests help` | Help |
| `/mobchests items` | Preview relics; only admins may receive items |
| `/mobchests reload` | Reload configuration (admin) |
| `/mobchests give <player> <item>` | Grant a relic (admin) |

Alias: `/mobchest`. Admin permission: `mobchests.admin`.

## Build and verification

Use Java 25 and Gradle 9.5.1: `gradle clean build`. Output: `plugin/build/libs/`. The main branch runs source regression checks, compilation, JAR checks and a Paper server/RCON smoke test. Live multiplayer and in-game resource-pack rendering require manual testing.

See [gameplay](docs/GAMEPLAY.md) and [testing checklist](docs/TESTING.md).

## License

See [LICENSE](LICENSE) for the plugin code; external assets retain their own terms.
