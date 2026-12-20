package com.theotherplayer.command;

import com.theotherplayer.entity.ManiacEntity;
import com.theotherplayer.registry.ModEntities;
import net.fabricmc.fabric.api.command.v2.CommandRegistrationCallback;
import net.minecraft.server.command.CommandManager;
import net.minecraft.server.command.ServerCommandSource;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.text.Text;
import net.minecraft.util.math.Vec3d;

import java.util.List;

public final class ManiacCommand {
    private ManiacCommand() {
    }

    public static void register() {
        CommandRegistrationCallback.EVENT.register((dispatcher, registryAccess, environment) -> {
            dispatcher.register(CommandManager.literal("maniac")
                    .requires(source -> source.hasPermissionLevel(2))
                    .then(CommandManager.literal("spawn")
                            .executes(ctx -> spawnManiac(ctx.getSource())))
                    .then(CommandManager.literal("status")
                            .executes(ctx -> statusManiac(ctx.getSource())))
                    .then(CommandManager.literal("calm")
                            .executes(ctx -> calmManiac(ctx.getSource())))
                    .then(CommandManager.literal("remove")
                            .executes(ctx -> removeManiac(ctx.getSource())))
            );
        });
    }

    private static int spawnManiac(ServerCommandSource source) {
        ServerWorld world = source.getWorld();
        Vec3d pos = source.getPosition();
        ManiacEntity entity = ModEntities.MANIAC.create(world);
        if (entity == null) {
            source.sendError(Text.literal("Не удалось создать сущность маньяка."));
            return 0;
        }
        entity.refreshPositionAndAngles(pos.x + 2.0, pos.y, pos.z + 2.0, 0.0f, 0.0f);
        world.spawnEntity(entity);
        source.sendFeedback(() -> Text.literal("Маньяк создан: "
                + String.format("%.1f, %.1f, %.1f", entity.getX(), entity.getY(), entity.getZ())), false);
        return 1;
    }

    private static int statusManiac(ServerCommandSource source) {
        ServerWorld world = source.getWorld();
        List<? extends ManiacEntity> list = world.getEntitiesByType(ModEntities.MANIAC, e -> true);
        if (list.isEmpty()) {
            source.sendFeedback(() -> Text.literal("Загруженных маньяков в этом измерении нет."), false);
            return 0;
        }
        source.sendFeedback(() -> Text.literal("Найдено маньяков: " + list.size()), false);
        for (ManiacEntity m : list) {
            source.sendFeedback(() -> Text.literal(String.format(
                    " - HP: %.1f/%.1f | Позиция: %.1f, %.1f, %.1f | Этап: 1",
                    m.getHealth(), m.getMaxHealth(), m.getX(), m.getY(), m.getZ()
            )), false);
        }
        return list.size();
    }

    private static int calmManiac(ServerCommandSource source) {
        ServerWorld world = source.getWorld();
        List<? extends ManiacEntity> list = world.getEntitiesByType(ModEntities.MANIAC, e -> true);
        for (ManiacEntity m : list) {
            m.calmDown();
        }
        int count = list.size();
        source.sendFeedback(() -> Text.literal("Успокоено маньяков: " + count), false);
        return count;
    }

    private static int removeManiac(ServerCommandSource source) {
        ServerWorld world = source.getWorld();
        List<? extends ManiacEntity> list = world.getEntitiesByType(ModEntities.MANIAC, e -> true);
        int count = list.size();
        for (ManiacEntity m : list) {
            m.discard();
        }
        source.sendFeedback(() -> Text.literal("Удалено маньяков: " + count), false);
        return count;
    }
}
