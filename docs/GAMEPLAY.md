# Gameplay

1. First right-click freezes a supported mob in place.
2. Second right-click animates the real mob using vanilla entity pitch and opens its loot GUI after a sound/particle effect.
3. Loot is generated once, saved on the mob, and can be reopened without rerolling. Current 27-slot and legacy 54-slot inventories preserve their slots.
4. Closing restores the original AI and physics state. Interrupted sessions recover saved loot.
5. If the chest was used, remaining saved items replace native item drops on death. Normal XP remains.

One player cannot open simultaneous mob sessions. Chest opening is aborted if the player leaves the world, disconnects, or moves more than eight blocks away. A missing or overflowing saved inventory is rejected rather than silently replaced.

The generic Paper animation is not an independent split-body hinge; different entity renderers can interpret pitch differently. Custom relic visuals require the companion resource pack.

## Creator mode

New treasure discovery: 32-tick cinematic reveal by default, gold title and distinct relic sound and particles. Personal discovery milestones every ten newly revealed mobs. Existing saves do not receive duplicate discovery rewards. Freeze timeout defaults to 30 seconds. All effects are server-side and configurable.
