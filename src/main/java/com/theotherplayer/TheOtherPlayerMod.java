package com.theotherplayer;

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
