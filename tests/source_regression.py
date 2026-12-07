from pathlib import Path
import re
p=Path('plugin/src/main/java/in/ultraop/mobchests')
l=(p/'listener/MobChestListener.java').read_text()
c=(p/'command/MobChestsCommand.java').read_text()
m=(p/'loot/CustomMobItems.java').read_text()
assert 'openers.containsValue(player.getUniqueId())' in l
assert 'activeInventories.get(holder.mobId()) != event.getInventory()' in l
assert 'player.getOpenInventory().getTopInventory() != inventory' in l
assert 'contents.length == 54 ? 54' in l
assert 'startFreezeEnforcer(mob)' not in l.split('public void shutdown()')[1]
assert 'startFreezeEnforcer(mob)' not in l.split('public void onChunkUnload')[1].split('private void persistPlayerOpenInventory')[0]
assert 'if(d!=null&&p.hasPermission("mobchests.admin"))' in c
items=re.findall(r'new Definition\("([^"]+)",\s*"([^"]+)",\s*Material\.(\w+)',m)
assert len(items)==102, len(items)
assert len({x[0] for x in items})==len(items)
assert len({x[1] for x in items})==len(items)
assert ('god_of_thunder','GOD OF THUNDER','MACE') in items
assert ('suns_grace',"SUN'S GRACE",'MACE') in items
print('Source regression guards passed; runtime behavior requires Paper tests.')

assert 'holder.bind(inventory)' in l.split('private Inventory loadSavedInventory')[1].split('private void persistInventory')[0]
assert 'Missing saved loot for used chest' in l
assert 'Saved loot exceeds chest capacity; original data retained' in l
assert 'opener.getLocation().distanceSquared(mob.getLocation()) > 64.0' in l

assert 'revealPendingKey' in l and 'remove(revealPendingKey)' in l
assert 'freeze.timeout-seconds' in l
assert 'live != null ? live.getContents()' in l
assert 'recordDiscovery(player, mob, relicCount, cinematic)' in l
assert 'relic_id' in m
assert 'count % 10 == 0' in l
version='1.0.0-rc.1'
for path in ['README.md','CHANGELOG.md','PROJECT_STATUS.md','build.gradle.kts','plugin/src/main/resources/plugin.yml','.github/workflows/build.yml']:
    assert version in Path(path).read_text(), path
