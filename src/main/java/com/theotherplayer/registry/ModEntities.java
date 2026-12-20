package com.theotherplayer.registry;

import com.theotherplayer.TheOtherPlayerMod;
import com.theotherplayer.entity.ManiacEntity;
import net.fabricmc.fabric.api.object.builder.v1.entity.FabricDefaultAttributeRegistry;
import net.fabricmc.fabric.api.object.builder.v1.entity.FabricEntityTypeBuilder;
import net.minecraft.entity.EntityDimensions;
import net.minecraft.entity.EntityType;
import net.minecraft.entity.SpawnGroup;
import net.minecraft.registry.Registries;
import net.minecraft.registry.Registry;
import net.minecraft.util.Identifier;

public final class ModEntities {
    public static final EntityType<ManiacEntity> MANIAC = Registry.register(
            Registries.ENTITY_TYPE,
            new Identifier(TheOtherPlayerMod.MOD_ID, "maniac"),
            FabricEntityTypeBuilder.create(SpawnGroup.MONSTER, ManiacEntity::new)
                    .dimensions(EntityDimensions.fixed(0.6f, 2.05f))
                    .trackRangeBlocks(96)
                    .build()
    );

    private ModEntities() {
    }

    public static void register() {
        FabricDefaultAttributeRegistry.register(MANIAC, ManiacEntity.createManiacAttributes());
    }
}
