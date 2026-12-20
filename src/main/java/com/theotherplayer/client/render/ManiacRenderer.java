package com.theotherplayer.client.render;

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
