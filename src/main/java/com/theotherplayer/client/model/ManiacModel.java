package com.theotherplayer.client.model;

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
