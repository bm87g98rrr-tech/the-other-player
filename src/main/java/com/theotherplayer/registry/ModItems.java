package com.theotherplayer.registry;

import com.theotherplayer.TheOtherPlayerMod;
import net.fabricmc.fabric.api.item.v1.FabricItemSettings;
import net.fabricmc.fabric.api.itemgroup.v1.ItemGroupEvents;
import net.minecraft.item.Item;
import net.minecraft.item.ItemGroups;
import net.minecraft.item.SpawnEggItem;
import net.minecraft.registry.Registries;
import net.minecraft.registry.Registry;
import net.minecraft.util.Identifier;

public final class ModItems {
    public static final Item MANIAC_SPAWN_EGG = Registry.register(
            Registries.ITEM,
            new Identifier(TheOtherPlayerMod.MOD_ID, "maniac_spawn_egg"),
            new SpawnEggItem(ModEntities.MANIAC, 0x1A1A1F, 0x6B1515, new FabricItemSettings())
    );

    private ModItems() {
    }

    public static void register() {
        ItemGroupEvents.modifyEntriesEvent(ItemGroups.SPAWN_EGGS)
                .register(entries -> entries.add(MANIAC_SPAWN_EGG));
    }
}
