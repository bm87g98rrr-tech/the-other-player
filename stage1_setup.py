import os
import struct
import zlib

FILES = {
    "settings.gradle": r'''pluginManagement {
    repositories {
        maven {
            name = 'Fabric'
            url = 'https://maven.fabricmc.net/'
        }
        mavenCentral()
        gradlePluginPortal()
    }
}
''',

    "gradle.properties": r'''org.gradle.jvmargs=-Xmx2G
org.gradle.parallel=true

minecraft_version=1.20.1
yarn_mappings=1.20.1+build.10
loader_version=0.16.10
fabric_version=0.92.2+1.20.1
geckolib_version=4.8.4

mod_version=1.20.1
maven_group=com.theotherplayer
archives_base_name=THE_OTHER_PLAYER
''',

    "build.gradle": r'''plugins {
    id 'fabric-loom' version '1.7-SNAPSHOT'
    id 'maven-publish'
}

version = project.mod_version
group = project.maven_group

base {
    archivesName = project.archives_base_name
}

repositories {
    maven {
        name = 'GeckoLib'
        url 'https://dl.cloudsmith.io/public/geckolib3/geckolib/maven/'
        content {
            includeGroupByRegex("software\\.bernie.*")
            includeGroup("com.eliotlash.mclib")
        }
    }
}

dependencies {
    minecraft "com.mojang:minecraft:${project.minecraft_version}"
    mappings "net.fabricmc:yarn:${project.yarn_mappings}:v2"
    modImplementation "net.fabricmc:fabric-loader:${project.loader_version}"
    modImplementation "net.fabricmc.fabric-api:fabric-api:${project.fabric_version}"
    modImplementation "software.bernie.geckolib:geckolib-fabric-1.20.1:${project.geckolib_version}"
    implementation "com.eliotlash.mclib:mclib:20"
}

processResources {
    inputs.property "version", project.version
    filesMatching("fabric.mod.json") {
        expand "version": project.version
    }
}

tasks.withType(JavaCompile).configureEach {
    it.options.release = 17
    it.options.encoding = "UTF-8"
}

java {
    withSourcesJar()
    sourceCompatibility = JavaVersion.VERSION_17
    targetCompatibility = JavaVersion.VERSION_17
}
''',

    "src/main/resources/fabric.mod.json": r'''{
  "schemaVersion": 1,
  "id": "the_other_player",
  "version": "${version}",
  "name": "THE OTHER PLAYER",
  "description": "Autonomous horror entity living independently in the Minecraft world.",
  "authors": ["THE OTHER PLAYER Dev"],
  "license": "All-Rights-Reserved",
  "icon": "assets/the_other_player/icon.png",
  "environment": "*",
  "entrypoints": {
    "main": [
      "com.theotherplayer.TheOtherPlayerMod"
    ],
    "client": [
      "com.theotherplayer.TheOtherPlayerClient"
    ]
  },
  "depends": {
    "fabricloader": ">=0.15.0",
    "minecraft": "~1.20.1",
    "java": ">=17",
    "fabric-api": "*",
    "geckolib": ">=4.4.0"
  }
}
''',

    "src/main/resources/assets/the_other_player/lang/ru_ru.json": r'''{
  "entity.the_other_player.maniac": "Другой Игрок",
  "item.the_other_player.maniac_spawn_egg": "Яйцо призыва маньяка"
}
''',

    "src/main/resources/assets/the_other_player/lang/en_us.json": r'''{
  "entity.the_other_player.maniac": "The Other Player",
  "item.the_other_player.maniac_spawn_egg": "Maniac Spawn Egg"
}
''',

    "src/main/resources/assets/the_other_player/models/item/maniac_spawn_egg.json": r'''{
  "parent": "minecraft:item/template_spawn_egg"
}
''',

    "src/main/resources/assets/the_other_player/geo/entity/maniac.geo.json": r'''{
  "format_version": "1.12.0",
  "minecraft:geometry": [
    {
      "description": {
        "identifier": "geometry.maniac",
        "texture_width": 64,
        "texture_height": 64,
        "visible_bounds_width": 2,
        "visible_bounds_height": 3.5,
        "visible_bounds_offset": [0, 1.25, 0]
      },
      "bones": [
        {
          "name": "root",
          "pivot": [0, 0, 0]
        },
        {
          "name": "body",
          "parent": "root",
          "pivot": [0, 13, 0],
          "cubes": [
            { "origin": [-3.5, 13, -2], "size": [7, 6, 4], "uv": [0, 16] }
          ]
        },
        {
          "name": "chest",
          "parent": "body",
          "pivot": [0, 19, 0],
          "cubes": [
            { "origin": [-4, 19, -2], "size": [8, 7, 4], "uv": [24, 16] }
          ]
        },
        {
          "name": "neck",
          "parent": "chest",
          "pivot": [0, 25.5, 0],
          "cubes": [
            { "origin": [-1.5, 25.5, -1.5], "size": [3, 2, 3], "uv": [28, 0] }
          ]
        },
        {
          "name": "head",
          "parent": "neck",
          "pivot": [0, 27, 0],
          "cubes": [
            { "origin": [-3.5, 27, -3.5], "size": [7, 8, 7], "uv": [0, 0] }
          ]
        },
        {
          "name": "left_arm",
          "parent": "chest",
          "pivot": [4.5, 25, 0],
          "cubes": [
            { "origin": [4, 18, -1.5], "size": [3, 7, 3], "uv": [0, 28] }
          ]
        },
        {
          "name": "left_forearm",
          "parent": "left_arm",
          "pivot": [5.5, 18, 0],
          "cubes": [
            { "origin": [4.2, 10, -1.3], "size": [2.6, 8, 2.6], "uv": [14, 28] }
          ]
        },
        {
          "name": "right_arm",
          "parent": "chest",
          "pivot": [-4.5, 25, 0],
          "cubes": [
            { "origin": [-7, 18, -1.5], "size": [3, 7, 3], "uv": [28, 28] }
          ]
        },
        {
          "name": "right_forearm",
          "parent": "right_arm",
          "pivot": [-5.5, 18, 0],
          "cubes": [
            { "origin": [-6.8, 10, -1.3], "size": [2.6, 8, 2.6], "uv": [42, 28] }
          ]
        },
        {
          "name": "left_leg",
          "parent": "root",
          "pivot": [1.9, 13, 0],
          "cubes": [
            { "origin": [0.2, 6, -1.8], "size": [3.4, 7, 3.6], "uv": [0, 42] }
          ]
        },
        {
          "name": "left_shin",
          "parent": "left_leg",
          "pivot": [1.9, 6.5, 0],
          "cubes": [
            { "origin": [0.4, 0, -1.5], "size": [3, 6.5, 3], "uv": [16, 42] }
          ]
        },
        {
          "name": "right_leg",
          "parent": "root",
          "pivot": [-1.9, 13, 0],
          "cubes": [
            { "origin": [-3.6, 6, -1.8], "size": [3.4, 7, 3.6], "uv": [30, 42] }
          ]
        },
        {
          "name": "right_shin",
          "parent": "right_leg",
          "pivot": [-1.9, 6.5, 0],
          "cubes": [
            { "origin": [-3.4, 0, -1.5], "size": [3, 6.5, 3], "uv": [46, 42] }
          ]
        }
      ]
    }
  ]
}
''',

    "src/main/resources/assets/the_other_player/animations/entity/maniac.animation.json": r'''{
  "format_version": "1.8.0",
  "animations": {
    "animation.maniac.idle": {
      "loop": true,
      "animation_length": 3.0,
      "bones": {
        "chest": {
          "rotation": {
            "0.0": [2, 0, 0],
            "1.5": [4.5, 0, 0],
            "3.0": [2, 0, 0]
          }
        },
        "head": {
          "rotation": {
            "0.0": [-2, 0, 2],
            "1.5": [0, 0, -2],
            "3.0": [-2, 0, 2]
          }
        },
        "left_arm": {
          "rotation": {
            "0.0": [3, 0, 4],
            "1.5": [6, 0, 6],
            "3.0": [3, 0, 4]
          }
        },
        "right_arm": {
          "rotation": {
            "0.0": [3, 0, -4],
            "1.5": [6, 0, -6],
            "3.0": [3, 0, -4]
          }
        }
      }
    },
    "animation.maniac.walk": {
      "loop": true,
      "animation_length": 1.2,
      "bones": {
        "body": {
          "position": {
            "0.0": [0, 0, 0],
            "0.3": [0, 0.4, 0],
            "0.6": [0, 0, 0],
            "0.9": [0, 0.4, 0],
            "1.2": [0, 0, 0]
          }
        },
        "chest": {
          "rotation": {
            "0.0": [5, -3, 0],
            "0.6": [5, 3, 0],
            "1.2": [5, -3, 0]
          }
        },
        "left_leg": {
          "rotation": {
            "0.0": [-22, 0, 0],
            "0.6": [22, 0, 0],
            "1.2": [-22, 0, 0]
          }
        },
        "left_shin": {
          "rotation": {
            "0.0": [6, 0, 0],
            "0.3": [24, 0, 0],
            "0.6": [8, 0, 0],
            "1.2": [6, 0, 0]
          }
        },
        "right_leg": {
          "rotation": {
            "0.0": [22, 0, 0],
            "0.6": [-22, 0, 0],
            "1.2": [22, 0, 0]
          }
        },
        "right_shin": {
          "rotation": {
            "0.0": [8, 0, 0],
            "0.6": [6, 0, 0],
            "0.9": [24, 0, 0],
            "1.2": [8, 0, 0]
          }
        },
        "left_arm": {
          "rotation": {
            "0.0": [16, 0, 4],
            "0.6": [-16, 0, 4],
            "1.2": [16, 0, 4]
          }
        },
        "right_arm": {
          "rotation": {
            "0.0": [-16, 0, -4],
            "0.6": [16, 0, -4],
            "1.2": [-16, 0, -4]
          }
        }
      }
    }
  }
}
''',

    "src/main/java/com/theotherplayer/TheOtherPlayerMod.java": r'''package com.theotherplayer;

import com.theotherplayer.command.ManiacCommand;
import com.theotherplayer.registry.ModEntities;
import com.theotherplayer.registry.ModItems;
import net.fabricmc.api.ModInitializer;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import software.bernie.geckolib.GeckoLib;

public class TheOtherPlayerMod implements ModInitializer {
    public static final String MOD_ID = "the_other_player";
    public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);

    @Override
    public void onInitialize() {
        GeckoLib.initialize();
        ModEntities.register();
        ModItems.register();
        ManiacCommand.register();
        LOGGER.info("THE OTHER PLAYER (Stage 1) initialized.");
    }
}
''',

    "src/main/java/com/theotherplayer/TheOtherPlayerClient.java": r'''package com.theotherplayer;

import com.theotherplayer.client.render.ManiacRenderer;
import com.theotherplayer.registry.ModEntities;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.rendering.v1.EntityRendererRegistry;

public class TheOtherPlayerClient implements ClientModInitializer {
    @Override
    public void onInitializeClient() {
        EntityRendererRegistry.register(ModEntities.MANIAC, ManiacRenderer::new);
    }
}
''',

    "src/main/java/com/theotherplayer/registry/ModEntities.java": r'''package com.theotherplayer.registry;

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
''',

    "src/main/java/com/theotherplayer/registry/ModItems.java": r'''package com.theotherplayer.registry;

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
''',

    "src/main/java/com/theotherplayer/entity/ManiacEntity.java": r'''package com.theotherplayer.entity;

import net.minecraft.entity.EntityType;
import net.minecraft.entity.ai.goal.LookAroundGoal;
import net.minecraft.entity.ai.goal.LookAtEntityGoal;
import net.minecraft.entity.ai.goal.SwimGoal;
import net.minecraft.entity.ai.goal.WanderAroundFarGoal;
import net.minecraft.entity.attribute.DefaultAttributeContainer;
import net.minecraft.entity.attribute.EntityAttributes;
import net.minecraft.entity.mob.PathAwareEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.world.World;
import software.bernie.geckolib.animatable.GeoEntity;
import software.bernie.geckolib.core.animatable.instance.AnimatableInstanceCache;
import software.bernie.geckolib.core.animation.AnimatableManager;
import software.bernie.geckolib.core.animation.AnimationController;
import software.bernie.geckolib.core.animation.AnimationState;
import software.bernie.geckolib.core.animation.RawAnimation;
import software.bernie.geckolib.core.object.PlayState;
import software.bernie.geckolib.util.GeckoLibUtil;

public class ManiacEntity extends PathAwareEntity implements GeoEntity {
    private static final RawAnimation IDLE_ANIM = RawAnimation.begin().thenLoop("animation.maniac.idle");
    private static final RawAnimation WALK_ANIM = RawAnimation.begin().thenLoop("animation.maniac.walk");

    private final AnimatableInstanceCache cache = GeckoLibUtil.createInstanceCache(this);

    public ManiacEntity(EntityType<? extends PathAwareEntity> entityType, World world) {
        super(entityType, world);
        this.setPersistent();
    }

    public static DefaultAttributeContainer.Builder createManiacAttributes() {
        return PathAwareEntity.createMobAttributes()
                .add(EntityAttributes.GENERIC_MAX_HEALTH, 60.0)
                .add(EntityAttributes.GENERIC_MOVEMENT_SPEED, 0.27)
                .add(EntityAttributes.GENERIC_ATTACK_DAMAGE, 7.0)
                .add(EntityAttributes.GENERIC_FOLLOW_RANGE, 48.0)
                .add(EntityAttributes.GENERIC_KNOCKBACK_RESISTANCE, 0.3);
    }

    @Override
    protected void initGoals() {
        this.goalSelector.add(0, new SwimGoal(this));
        this.goalSelector.add(1, new WanderAroundFarGoal(this, 0.75));
        this.goalSelector.add(2, new LookAtEntityGoal(this, PlayerEntity.class, 24.0f));
        this.goalSelector.add(3, new LookAroundGoal(this));
    }

    @Override
    public boolean canImmediatelyDespawn(double distanceSquared) {
        return false;
    }

    public void calmDown() {
        this.setTarget(null);
        this.getNavigation().stop();
    }

    @Override
    public void registerControllers(AnimatableManager.ControllerRegistrar controllers) {
        controllers.add(new AnimationController<>(this, "main_controller", 5, this::movementPredicate));
    }

    private PlayState movementPredicate(AnimationState<ManiacEntity> state) {
        if (state.isMoving()) {
            return state.setAndContinue(WALK_ANIM);
        }
        return state.setAndContinue(IDLE_ANIM);
    }

    @Override
    public AnimatableInstanceCache getAnimatableInstanceCache() {
        return this.cache;
    }
}
''',

    "src/main/java/com/theotherplayer/client/model/ManiacModel.java": r'''package com.theotherplayer.client.model;

import com.theotherplayer.TheOtherPlayerMod;
import com.theotherplayer.entity.ManiacEntity;
import net.minecraft.util.Identifier;
import software.bernie.geckolib.model.GeoModel;

public class ManiacModel extends GeoModel<ManiacEntity> {
    private static final Identifier MODEL = new Identifier(TheOtherPlayerMod.MOD_ID, "geo/entity/maniac.geo.json");
    private static final Identifier TEXTURE = new Identifier(TheOtherPlayerMod.MOD_ID, "textures/entity/maniac.png");
    private static final Identifier ANIMATION = new Identifier(TheOtherPlayerMod.MOD_ID, "animations/entity/maniac.animation.json");

    @Override
    public Identifier getModelResource(ManiacEntity animatable) {
        return MODEL;
    }

    @Override
    public Identifier getTextureResource(ManiacEntity animatable) {
        return TEXTURE;
    }

    @Override
    public Identifier getAnimationResource(ManiacEntity animatable) {
        return ANIMATION;
    }
}
''',

    "src/main/java/com/theotherplayer/client/render/ManiacRenderer.java": r'''package com.theotherplayer.client.render;

import com.theotherplayer.client.model.ManiacModel;
import com.theotherplayer.entity.ManiacEntity;
import net.minecraft.client.render.entity.EntityRendererFactory;
import software.bernie.geckolib.renderer.GeoEntityRenderer;

public class ManiacRenderer extends GeoEntityRenderer<ManiacEntity> {
    public ManiacRenderer(EntityRendererFactory.Context renderManager) {
        super(renderManager, new ManiacModel());
        this.shadowRadius = 0.45f;
    }
}
''',

    "src/main/java/com/theotherplayer/command/ManiacCommand.java": r'''package com.theotherplayer.command;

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
'''
}


def write_png(path, width, height, pixels):
    raw = bytearray()
    for row in pixels:
        raw.append(0)
        for r, g, b, a in row:
            raw.extend((r, g, b, a))

    def chunk(tag, data):
        return (
            struct.pack(">I", len(data))
            + tag
            + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        )

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    png = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", ihdr)
        + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
        + chunk(b"IEND", b"")
    )
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(png)


def fill_rect(grid, x0, y0, w, h, color):
    for y in range(y0, min(len(grid), y0 + h)):
        for x in range(x0, min(len(grid[0]), x0 + w)):
            grid[y][x] = color


def generate_textures():
    # 64x64 maniac texture
    tex = [[(24, 25, 30, 255) for _ in range(64)] for _ in range(64)]
    # Head UV (0..28, 0..15): pale desaturated skin + dark hair & sunken eyes
    fill_rect(tex, 0, 0, 28, 15, (168, 159, 150, 255))
    fill_rect(tex, 0, 0, 28, 9, (22, 22, 26, 255))
    # Front face of 7x8x7 head starts at x=7, y=7, size 7x8
    fill_rect(tex, 7, 7, 7, 8, (175, 166, 156, 255))
    fill_rect(tex, 7, 7, 7, 2, (20, 20, 24, 255))
    # Shadowed eyes
    tex[10][8] = (18, 16, 18, 255)
    tex[10][9] = (32, 28, 30, 255)
    tex[10][11] = (32, 28, 30, 255)
    tex[10][12] = (18, 16, 18, 255)
    # Neck
    fill_rect(tex, 28, 0, 12, 5, (132, 124, 118, 255))
    # Body & chest: dark worn coat
    fill_rect(tex, 0, 16, 48, 12, (27, 29, 34, 255))
    fill_rect(tex, 28, 20, 8, 7, (20, 21, 25, 255))
    # Arms: dark sleeves + pale gaunt hands at bottom of forearms
    fill_rect(tex, 0, 28, 56, 13, (25, 27, 32, 255))
    fill_rect(tex, 14, 36, 12, 4, (160, 150, 142, 255))
    fill_rect(tex, 42, 36, 12, 4, (160, 150, 142, 255))
    # Legs: dark trousers + darker boots
    fill_rect(tex, 0, 42, 58, 12, (20, 21, 26, 255))
    fill_rect(tex, 16, 49, 12, 3, (12, 12, 15, 255))
    fill_rect(tex, 46, 49, 12, 3, (12, 12, 15, 255))
    write_png("src/main/resources/assets/the_other_player/textures/entity/maniac.png", 64, 64, tex)

    # 32x32 mod icon
    icon = [[(16, 16, 20, 255) for _ in range(32)] for _ in range(32)]
    fill_rect(icon, 10, 6, 12, 12, (168, 159, 150, 255))
    fill_rect(icon, 10, 6, 12, 3, (22, 22, 26, 255))
    fill_rect(icon, 12, 11, 2, 2, (130, 20, 20, 255))
    fill_rect(icon, 18, 11, 2, 2, (130, 20, 20, 255))
    fill_rect(icon, 8, 18, 16, 14, (24, 26, 32, 255))
    write_png("src/main/resources/assets/the_other_player/icon.png", 32, 32, icon)


def main():
    for path, content in FILES.items():
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
    generate_textures()
    print("Stage 1 project files generated successfully.")


if __name__ == "__main__":
    main()
