// Made by docs/build_scripts/outfits/install.py: every costume frame is a list of shared 8x8 tiles.
static const u32 sOutfitTiles_Male[] = INCGFX_U32("graphics/object_events/outfits/tiles_male.png", ".4bpp");
static const u16 sOutfitMap_Male[] = INCBIN_U16("graphics/object_events/outfits/map_male.bin");
static const u32 sHoverboardTiles_Male[] = INCGFX_U32("graphics/object_events/outfits/hoverboard_male.png", ".4bpp");
static const u16 sHoverboardMap_Male[] = INCBIN_U16("graphics/object_events/outfits/hoverboard_male.bin");
static const struct TiledFrames sTiledFrames_HoverboardMale = {sHoverboardTiles_Male, sHoverboardMap_Male};
static const struct SpriteFrameImage sPicTable_HoverboardMale[] = {overworld_tiled_frames(sTiledFrames_HoverboardMale, 8, 8)};
static const u32 sOutfitTiles_Female[] = INCGFX_U32("graphics/object_events/outfits/tiles_female.png", ".4bpp");
static const u16 sOutfitMap_Female[] = INCBIN_U16("graphics/object_events/outfits/map_female.bin");
static const u32 sHoverboardTiles_Female[] = INCGFX_U32("graphics/object_events/outfits/hoverboard_female.png", ".4bpp");
static const u16 sHoverboardMap_Female[] = INCBIN_U16("graphics/object_events/outfits/hoverboard_female.bin");
static const struct TiledFrames sTiledFrames_HoverboardFemale = {sHoverboardTiles_Female, sHoverboardMap_Female};
static const struct SpriteFrameImage sPicTable_HoverboardFemale[] = {overworld_tiled_frames(sTiledFrames_HoverboardFemale, 8, 8)};

#define OUTFIT_INFO(palTag, px, anim, trk, refl, pics) { \
    .tileTag = TAG_NONE, .paletteTag = palTag, .reflectionPaletteTag = refl, .size = px * px / 2, .width = px, .height = px, \
    .paletteSlot = PALSLOT_PLAYER, .shadowSize = SHADOW_SIZE_M, .inanimate = FALSE, .compressed = FALSE, .tracks = trk, \
    .oam = &gObjectEventBaseOam_##px##x##px, .subspriteTables = sOamTables_##px##x##px, .anims = anim, .images = pics}

static const struct TiledFrames sTiledFrames_NexusCapeMaleNormal = {sOutfitTiles_Male, &sOutfitMap_Male[0]};
static const struct SpriteFrameImage sPicTable_NexusCapeMaleNormal[] = {overworld_tiled_frames(sTiledFrames_NexusCapeMaleNormal, 4, 4)};
static const struct TiledFrames sTiledFrames_NexusCapeMaleMachBike = {sOutfitTiles_Male, &sOutfitMap_Male[288]};
static const struct SpriteFrameImage sPicTable_NexusCapeMaleMachBike[] = {overworld_tiled_frames(sTiledFrames_NexusCapeMaleMachBike, 4, 4)};
static const struct TiledFrames sTiledFrames_NexusCapeMaleSurfing = {sOutfitTiles_Male, &sOutfitMap_Male[432]};
static const struct SpriteFrameImage sPicTable_NexusCapeMaleSurfing[] = {overworld_tiled_frames(sTiledFrames_NexusCapeMaleSurfing, 4, 4)};
static const struct TiledFrames sTiledFrames_NexusCapeMaleFieldMove = {sOutfitTiles_Male, &sOutfitMap_Male[624]};
static const struct SpriteFrameImage sPicTable_NexusCapeMaleFieldMove[] = {overworld_tiled_frames(sTiledFrames_NexusCapeMaleFieldMove, 4, 4)};
static const struct TiledFrames sTiledFrames_NexusCapeMaleFishing = {sOutfitTiles_Male, &sOutfitMap_Male[704]};
static const struct SpriteFrameImage sPicTable_NexusCapeMaleFishing[] = {overworld_tiled_frames(sTiledFrames_NexusCapeMaleFishing, 4, 4)};
static const struct TiledFrames sTiledFrames_NexusCapeMaleJetPack = {sOutfitTiles_Male, &sOutfitMap_Male[896]};
static const struct SpriteFrameImage sPicTable_NexusCapeMaleJetPack[] = {overworld_tiled_frames(sTiledFrames_NexusCapeMaleJetPack, 4, 4)};
static const struct TiledFrames sTiledFrames_NexusCapeMaleHoverboard = {sOutfitTiles_Male, &sOutfitMap_Male[1088]};
static const struct SpriteFrameImage sPicTable_NexusCapeMaleHoverboard[] = {overworld_tiled_frames(sTiledFrames_NexusCapeMaleHoverboard, 8, 8)};
static const struct TiledFrames sTiledFrames_NexusCapeFemaleNormal = {sOutfitTiles_Female, &sOutfitMap_Female[0]};
static const struct SpriteFrameImage sPicTable_NexusCapeFemaleNormal[] = {overworld_tiled_frames(sTiledFrames_NexusCapeFemaleNormal, 4, 4)};
static const struct TiledFrames sTiledFrames_NexusCapeFemaleMachBike = {sOutfitTiles_Female, &sOutfitMap_Female[288]};
static const struct SpriteFrameImage sPicTable_NexusCapeFemaleMachBike[] = {overworld_tiled_frames(sTiledFrames_NexusCapeFemaleMachBike, 4, 4)};
static const struct TiledFrames sTiledFrames_NexusCapeFemaleSurfing = {sOutfitTiles_Female, &sOutfitMap_Female[432]};
static const struct SpriteFrameImage sPicTable_NexusCapeFemaleSurfing[] = {overworld_tiled_frames(sTiledFrames_NexusCapeFemaleSurfing, 4, 4)};
static const struct TiledFrames sTiledFrames_NexusCapeFemaleFieldMove = {sOutfitTiles_Female, &sOutfitMap_Female[624]};
static const struct SpriteFrameImage sPicTable_NexusCapeFemaleFieldMove[] = {overworld_tiled_frames(sTiledFrames_NexusCapeFemaleFieldMove, 4, 4)};
static const struct TiledFrames sTiledFrames_NexusCapeFemaleFishing = {sOutfitTiles_Female, &sOutfitMap_Female[704]};
static const struct SpriteFrameImage sPicTable_NexusCapeFemaleFishing[] = {overworld_tiled_frames(sTiledFrames_NexusCapeFemaleFishing, 4, 4)};
static const struct TiledFrames sTiledFrames_NexusCapeFemaleJetPack = {sOutfitTiles_Female, &sOutfitMap_Female[896]};
static const struct SpriteFrameImage sPicTable_NexusCapeFemaleJetPack[] = {overworld_tiled_frames(sTiledFrames_NexusCapeFemaleJetPack, 4, 4)};
static const struct TiledFrames sTiledFrames_NexusCapeFemaleHoverboard = {sOutfitTiles_Female, &sOutfitMap_Female[1088]};
static const struct SpriteFrameImage sPicTable_NexusCapeFemaleHoverboard[] = {overworld_tiled_frames(sTiledFrames_NexusCapeFemaleHoverboard, 8, 8)};
static const struct TiledFrames sTiledFrames_EverydayMaleNormal = {sOutfitTiles_Male, &sOutfitMap_Male[2816]};
static const struct SpriteFrameImage sPicTable_EverydayMaleNormal[] = {overworld_tiled_frames(sTiledFrames_EverydayMaleNormal, 4, 4)};
static const struct TiledFrames sTiledFrames_EverydayMaleMachBike = {sOutfitTiles_Male, &sOutfitMap_Male[3104]};
static const struct SpriteFrameImage sPicTable_EverydayMaleMachBike[] = {overworld_tiled_frames(sTiledFrames_EverydayMaleMachBike, 4, 4)};
static const struct TiledFrames sTiledFrames_EverydayMaleSurfing = {sOutfitTiles_Male, &sOutfitMap_Male[3248]};
static const struct SpriteFrameImage sPicTable_EverydayMaleSurfing[] = {overworld_tiled_frames(sTiledFrames_EverydayMaleSurfing, 4, 4)};
static const struct TiledFrames sTiledFrames_EverydayMaleFieldMove = {sOutfitTiles_Male, &sOutfitMap_Male[3440]};
static const struct SpriteFrameImage sPicTable_EverydayMaleFieldMove[] = {overworld_tiled_frames(sTiledFrames_EverydayMaleFieldMove, 4, 4)};
static const struct TiledFrames sTiledFrames_EverydayMaleFishing = {sOutfitTiles_Male, &sOutfitMap_Male[3520]};
static const struct SpriteFrameImage sPicTable_EverydayMaleFishing[] = {overworld_tiled_frames(sTiledFrames_EverydayMaleFishing, 4, 4)};
static const struct TiledFrames sTiledFrames_EverydayMaleJetPack = {sOutfitTiles_Male, &sOutfitMap_Male[3712]};
static const struct SpriteFrameImage sPicTable_EverydayMaleJetPack[] = {overworld_tiled_frames(sTiledFrames_EverydayMaleJetPack, 4, 4)};
static const struct TiledFrames sTiledFrames_EverydayMaleHoverboard = {sOutfitTiles_Male, &sOutfitMap_Male[3904]};
static const struct SpriteFrameImage sPicTable_EverydayMaleHoverboard[] = {overworld_tiled_frames(sTiledFrames_EverydayMaleHoverboard, 8, 8)};
static const struct TiledFrames sTiledFrames_EverydayFemaleNormal = {sOutfitTiles_Female, &sOutfitMap_Female[2816]};
static const struct SpriteFrameImage sPicTable_EverydayFemaleNormal[] = {overworld_tiled_frames(sTiledFrames_EverydayFemaleNormal, 4, 4)};
static const struct TiledFrames sTiledFrames_EverydayFemaleMachBike = {sOutfitTiles_Female, &sOutfitMap_Female[3104]};
static const struct SpriteFrameImage sPicTable_EverydayFemaleMachBike[] = {overworld_tiled_frames(sTiledFrames_EverydayFemaleMachBike, 4, 4)};
static const struct TiledFrames sTiledFrames_EverydayFemaleSurfing = {sOutfitTiles_Female, &sOutfitMap_Female[3248]};
static const struct SpriteFrameImage sPicTable_EverydayFemaleSurfing[] = {overworld_tiled_frames(sTiledFrames_EverydayFemaleSurfing, 4, 4)};
static const struct TiledFrames sTiledFrames_EverydayFemaleFieldMove = {sOutfitTiles_Female, &sOutfitMap_Female[3440]};
static const struct SpriteFrameImage sPicTable_EverydayFemaleFieldMove[] = {overworld_tiled_frames(sTiledFrames_EverydayFemaleFieldMove, 4, 4)};
static const struct TiledFrames sTiledFrames_EverydayFemaleFishing = {sOutfitTiles_Female, &sOutfitMap_Female[3520]};
static const struct SpriteFrameImage sPicTable_EverydayFemaleFishing[] = {overworld_tiled_frames(sTiledFrames_EverydayFemaleFishing, 4, 4)};
static const struct TiledFrames sTiledFrames_EverydayFemaleJetPack = {sOutfitTiles_Female, &sOutfitMap_Female[3712]};
static const struct SpriteFrameImage sPicTable_EverydayFemaleJetPack[] = {overworld_tiled_frames(sTiledFrames_EverydayFemaleJetPack, 4, 4)};
static const struct TiledFrames sTiledFrames_EverydayFemaleHoverboard = {sOutfitTiles_Female, &sOutfitMap_Female[3904]};
static const struct SpriteFrameImage sPicTable_EverydayFemaleHoverboard[] = {overworld_tiled_frames(sTiledFrames_EverydayFemaleHoverboard, 8, 8)};
static const struct TiledFrames sTiledFrames_RiftRunnerMaleNormal = {sOutfitTiles_Male, &sOutfitMap_Male[5632]};
static const struct SpriteFrameImage sPicTable_RiftRunnerMaleNormal[] = {overworld_tiled_frames(sTiledFrames_RiftRunnerMaleNormal, 4, 4)};
static const struct TiledFrames sTiledFrames_RiftRunnerMaleMachBike = {sOutfitTiles_Male, &sOutfitMap_Male[5920]};
static const struct SpriteFrameImage sPicTable_RiftRunnerMaleMachBike[] = {overworld_tiled_frames(sTiledFrames_RiftRunnerMaleMachBike, 4, 4)};
static const struct TiledFrames sTiledFrames_RiftRunnerMaleSurfing = {sOutfitTiles_Male, &sOutfitMap_Male[6064]};
static const struct SpriteFrameImage sPicTable_RiftRunnerMaleSurfing[] = {overworld_tiled_frames(sTiledFrames_RiftRunnerMaleSurfing, 4, 4)};
static const struct TiledFrames sTiledFrames_RiftRunnerMaleFieldMove = {sOutfitTiles_Male, &sOutfitMap_Male[6256]};
static const struct SpriteFrameImage sPicTable_RiftRunnerMaleFieldMove[] = {overworld_tiled_frames(sTiledFrames_RiftRunnerMaleFieldMove, 4, 4)};
static const struct TiledFrames sTiledFrames_RiftRunnerMaleFishing = {sOutfitTiles_Male, &sOutfitMap_Male[6336]};
static const struct SpriteFrameImage sPicTable_RiftRunnerMaleFishing[] = {overworld_tiled_frames(sTiledFrames_RiftRunnerMaleFishing, 4, 4)};
static const struct TiledFrames sTiledFrames_RiftRunnerMaleJetPack = {sOutfitTiles_Male, &sOutfitMap_Male[6528]};
static const struct SpriteFrameImage sPicTable_RiftRunnerMaleJetPack[] = {overworld_tiled_frames(sTiledFrames_RiftRunnerMaleJetPack, 4, 4)};
static const struct TiledFrames sTiledFrames_RiftRunnerMaleHoverboard = {sOutfitTiles_Male, &sOutfitMap_Male[6720]};
static const struct SpriteFrameImage sPicTable_RiftRunnerMaleHoverboard[] = {overworld_tiled_frames(sTiledFrames_RiftRunnerMaleHoverboard, 8, 8)};
static const struct TiledFrames sTiledFrames_RiftRunnerFemaleNormal = {sOutfitTiles_Female, &sOutfitMap_Female[5632]};
static const struct SpriteFrameImage sPicTable_RiftRunnerFemaleNormal[] = {overworld_tiled_frames(sTiledFrames_RiftRunnerFemaleNormal, 4, 4)};
static const struct TiledFrames sTiledFrames_RiftRunnerFemaleMachBike = {sOutfitTiles_Female, &sOutfitMap_Female[5920]};
static const struct SpriteFrameImage sPicTable_RiftRunnerFemaleMachBike[] = {overworld_tiled_frames(sTiledFrames_RiftRunnerFemaleMachBike, 4, 4)};
static const struct TiledFrames sTiledFrames_RiftRunnerFemaleSurfing = {sOutfitTiles_Female, &sOutfitMap_Female[6064]};
static const struct SpriteFrameImage sPicTable_RiftRunnerFemaleSurfing[] = {overworld_tiled_frames(sTiledFrames_RiftRunnerFemaleSurfing, 4, 4)};
static const struct TiledFrames sTiledFrames_RiftRunnerFemaleFieldMove = {sOutfitTiles_Female, &sOutfitMap_Female[6256]};
static const struct SpriteFrameImage sPicTable_RiftRunnerFemaleFieldMove[] = {overworld_tiled_frames(sTiledFrames_RiftRunnerFemaleFieldMove, 4, 4)};
static const struct TiledFrames sTiledFrames_RiftRunnerFemaleFishing = {sOutfitTiles_Female, &sOutfitMap_Female[6336]};
static const struct SpriteFrameImage sPicTable_RiftRunnerFemaleFishing[] = {overworld_tiled_frames(sTiledFrames_RiftRunnerFemaleFishing, 4, 4)};
static const struct TiledFrames sTiledFrames_RiftRunnerFemaleJetPack = {sOutfitTiles_Female, &sOutfitMap_Female[6528]};
static const struct SpriteFrameImage sPicTable_RiftRunnerFemaleJetPack[] = {overworld_tiled_frames(sTiledFrames_RiftRunnerFemaleJetPack, 4, 4)};
static const struct TiledFrames sTiledFrames_RiftRunnerFemaleHoverboard = {sOutfitTiles_Female, &sOutfitMap_Female[6720]};
static const struct SpriteFrameImage sPicTable_RiftRunnerFemaleHoverboard[] = {overworld_tiled_frames(sTiledFrames_RiftRunnerFemaleHoverboard, 8, 8)};
static const struct TiledFrames sTiledFrames_StarWalkerMaleNormal = {sOutfitTiles_Male, &sOutfitMap_Male[8448]};
static const struct SpriteFrameImage sPicTable_StarWalkerMaleNormal[] = {overworld_tiled_frames(sTiledFrames_StarWalkerMaleNormal, 4, 4)};
static const struct TiledFrames sTiledFrames_StarWalkerMaleMachBike = {sOutfitTiles_Male, &sOutfitMap_Male[8736]};
static const struct SpriteFrameImage sPicTable_StarWalkerMaleMachBike[] = {overworld_tiled_frames(sTiledFrames_StarWalkerMaleMachBike, 4, 4)};
static const struct TiledFrames sTiledFrames_StarWalkerMaleSurfing = {sOutfitTiles_Male, &sOutfitMap_Male[8880]};
static const struct SpriteFrameImage sPicTable_StarWalkerMaleSurfing[] = {overworld_tiled_frames(sTiledFrames_StarWalkerMaleSurfing, 4, 4)};
static const struct TiledFrames sTiledFrames_StarWalkerMaleFieldMove = {sOutfitTiles_Male, &sOutfitMap_Male[9072]};
static const struct SpriteFrameImage sPicTable_StarWalkerMaleFieldMove[] = {overworld_tiled_frames(sTiledFrames_StarWalkerMaleFieldMove, 4, 4)};
static const struct TiledFrames sTiledFrames_StarWalkerMaleFishing = {sOutfitTiles_Male, &sOutfitMap_Male[9152]};
static const struct SpriteFrameImage sPicTable_StarWalkerMaleFishing[] = {overworld_tiled_frames(sTiledFrames_StarWalkerMaleFishing, 4, 4)};
static const struct TiledFrames sTiledFrames_StarWalkerMaleJetPack = {sOutfitTiles_Male, &sOutfitMap_Male[9344]};
static const struct SpriteFrameImage sPicTable_StarWalkerMaleJetPack[] = {overworld_tiled_frames(sTiledFrames_StarWalkerMaleJetPack, 4, 4)};
static const struct TiledFrames sTiledFrames_StarWalkerMaleHoverboard = {sOutfitTiles_Male, &sOutfitMap_Male[9536]};
static const struct SpriteFrameImage sPicTable_StarWalkerMaleHoverboard[] = {overworld_tiled_frames(sTiledFrames_StarWalkerMaleHoverboard, 8, 8)};
static const struct TiledFrames sTiledFrames_StarWalkerFemaleNormal = {sOutfitTiles_Female, &sOutfitMap_Female[8448]};
static const struct SpriteFrameImage sPicTable_StarWalkerFemaleNormal[] = {overworld_tiled_frames(sTiledFrames_StarWalkerFemaleNormal, 4, 4)};
static const struct TiledFrames sTiledFrames_StarWalkerFemaleMachBike = {sOutfitTiles_Female, &sOutfitMap_Female[8736]};
static const struct SpriteFrameImage sPicTable_StarWalkerFemaleMachBike[] = {overworld_tiled_frames(sTiledFrames_StarWalkerFemaleMachBike, 4, 4)};
static const struct TiledFrames sTiledFrames_StarWalkerFemaleSurfing = {sOutfitTiles_Female, &sOutfitMap_Female[8880]};
static const struct SpriteFrameImage sPicTable_StarWalkerFemaleSurfing[] = {overworld_tiled_frames(sTiledFrames_StarWalkerFemaleSurfing, 4, 4)};
static const struct TiledFrames sTiledFrames_StarWalkerFemaleFieldMove = {sOutfitTiles_Female, &sOutfitMap_Female[9072]};
static const struct SpriteFrameImage sPicTable_StarWalkerFemaleFieldMove[] = {overworld_tiled_frames(sTiledFrames_StarWalkerFemaleFieldMove, 4, 4)};
static const struct TiledFrames sTiledFrames_StarWalkerFemaleFishing = {sOutfitTiles_Female, &sOutfitMap_Female[9152]};
static const struct SpriteFrameImage sPicTable_StarWalkerFemaleFishing[] = {overworld_tiled_frames(sTiledFrames_StarWalkerFemaleFishing, 4, 4)};
static const struct TiledFrames sTiledFrames_StarWalkerFemaleJetPack = {sOutfitTiles_Female, &sOutfitMap_Female[9344]};
static const struct SpriteFrameImage sPicTable_StarWalkerFemaleJetPack[] = {overworld_tiled_frames(sTiledFrames_StarWalkerFemaleJetPack, 4, 4)};
static const struct TiledFrames sTiledFrames_StarWalkerFemaleHoverboard = {sOutfitTiles_Female, &sOutfitMap_Female[9536]};
static const struct SpriteFrameImage sPicTable_StarWalkerFemaleHoverboard[] = {overworld_tiled_frames(sTiledFrames_StarWalkerFemaleHoverboard, 8, 8)};
static const struct TiledFrames sTiledFrames_FrostNovaMaleNormal = {sOutfitTiles_Male, &sOutfitMap_Male[11264]};
static const struct SpriteFrameImage sPicTable_FrostNovaMaleNormal[] = {overworld_tiled_frames(sTiledFrames_FrostNovaMaleNormal, 4, 4)};
static const struct TiledFrames sTiledFrames_FrostNovaMaleMachBike = {sOutfitTiles_Male, &sOutfitMap_Male[11552]};
static const struct SpriteFrameImage sPicTable_FrostNovaMaleMachBike[] = {overworld_tiled_frames(sTiledFrames_FrostNovaMaleMachBike, 4, 4)};
static const struct TiledFrames sTiledFrames_FrostNovaMaleSurfing = {sOutfitTiles_Male, &sOutfitMap_Male[11696]};
static const struct SpriteFrameImage sPicTable_FrostNovaMaleSurfing[] = {overworld_tiled_frames(sTiledFrames_FrostNovaMaleSurfing, 4, 4)};
static const struct TiledFrames sTiledFrames_FrostNovaMaleFieldMove = {sOutfitTiles_Male, &sOutfitMap_Male[11888]};
static const struct SpriteFrameImage sPicTable_FrostNovaMaleFieldMove[] = {overworld_tiled_frames(sTiledFrames_FrostNovaMaleFieldMove, 4, 4)};
static const struct TiledFrames sTiledFrames_FrostNovaMaleFishing = {sOutfitTiles_Male, &sOutfitMap_Male[11968]};
static const struct SpriteFrameImage sPicTable_FrostNovaMaleFishing[] = {overworld_tiled_frames(sTiledFrames_FrostNovaMaleFishing, 4, 4)};
static const struct TiledFrames sTiledFrames_FrostNovaMaleJetPack = {sOutfitTiles_Male, &sOutfitMap_Male[12160]};
static const struct SpriteFrameImage sPicTable_FrostNovaMaleJetPack[] = {overworld_tiled_frames(sTiledFrames_FrostNovaMaleJetPack, 4, 4)};
static const struct TiledFrames sTiledFrames_FrostNovaMaleHoverboard = {sOutfitTiles_Male, &sOutfitMap_Male[12352]};
static const struct SpriteFrameImage sPicTable_FrostNovaMaleHoverboard[] = {overworld_tiled_frames(sTiledFrames_FrostNovaMaleHoverboard, 8, 8)};
static const struct TiledFrames sTiledFrames_FrostNovaFemaleNormal = {sOutfitTiles_Female, &sOutfitMap_Female[11264]};
static const struct SpriteFrameImage sPicTable_FrostNovaFemaleNormal[] = {overworld_tiled_frames(sTiledFrames_FrostNovaFemaleNormal, 4, 4)};
static const struct TiledFrames sTiledFrames_FrostNovaFemaleMachBike = {sOutfitTiles_Female, &sOutfitMap_Female[11552]};
static const struct SpriteFrameImage sPicTable_FrostNovaFemaleMachBike[] = {overworld_tiled_frames(sTiledFrames_FrostNovaFemaleMachBike, 4, 4)};
static const struct TiledFrames sTiledFrames_FrostNovaFemaleSurfing = {sOutfitTiles_Female, &sOutfitMap_Female[11696]};
static const struct SpriteFrameImage sPicTable_FrostNovaFemaleSurfing[] = {overworld_tiled_frames(sTiledFrames_FrostNovaFemaleSurfing, 4, 4)};
static const struct TiledFrames sTiledFrames_FrostNovaFemaleFieldMove = {sOutfitTiles_Female, &sOutfitMap_Female[11888]};
static const struct SpriteFrameImage sPicTable_FrostNovaFemaleFieldMove[] = {overworld_tiled_frames(sTiledFrames_FrostNovaFemaleFieldMove, 4, 4)};
static const struct TiledFrames sTiledFrames_FrostNovaFemaleFishing = {sOutfitTiles_Female, &sOutfitMap_Female[11968]};
static const struct SpriteFrameImage sPicTable_FrostNovaFemaleFishing[] = {overworld_tiled_frames(sTiledFrames_FrostNovaFemaleFishing, 4, 4)};
static const struct TiledFrames sTiledFrames_FrostNovaFemaleJetPack = {sOutfitTiles_Female, &sOutfitMap_Female[12160]};
static const struct SpriteFrameImage sPicTable_FrostNovaFemaleJetPack[] = {overworld_tiled_frames(sTiledFrames_FrostNovaFemaleJetPack, 4, 4)};
static const struct TiledFrames sTiledFrames_FrostNovaFemaleHoverboard = {sOutfitTiles_Female, &sOutfitMap_Female[12352]};
static const struct SpriteFrameImage sPicTable_FrostNovaFemaleHoverboard[] = {overworld_tiled_frames(sTiledFrames_FrostNovaFemaleHoverboard, 8, 8)};
static const struct TiledFrames sTiledFrames_DarkAgentMaleNormal = {sOutfitTiles_Male, &sOutfitMap_Male[14080]};
static const struct SpriteFrameImage sPicTable_DarkAgentMaleNormal[] = {overworld_tiled_frames(sTiledFrames_DarkAgentMaleNormal, 4, 4)};
static const struct TiledFrames sTiledFrames_DarkAgentMaleMachBike = {sOutfitTiles_Male, &sOutfitMap_Male[14368]};
static const struct SpriteFrameImage sPicTable_DarkAgentMaleMachBike[] = {overworld_tiled_frames(sTiledFrames_DarkAgentMaleMachBike, 4, 4)};
static const struct TiledFrames sTiledFrames_DarkAgentMaleSurfing = {sOutfitTiles_Male, &sOutfitMap_Male[14512]};
static const struct SpriteFrameImage sPicTable_DarkAgentMaleSurfing[] = {overworld_tiled_frames(sTiledFrames_DarkAgentMaleSurfing, 4, 4)};
static const struct TiledFrames sTiledFrames_DarkAgentMaleFieldMove = {sOutfitTiles_Male, &sOutfitMap_Male[14704]};
static const struct SpriteFrameImage sPicTable_DarkAgentMaleFieldMove[] = {overworld_tiled_frames(sTiledFrames_DarkAgentMaleFieldMove, 4, 4)};
static const struct TiledFrames sTiledFrames_DarkAgentMaleFishing = {sOutfitTiles_Male, &sOutfitMap_Male[14784]};
static const struct SpriteFrameImage sPicTable_DarkAgentMaleFishing[] = {overworld_tiled_frames(sTiledFrames_DarkAgentMaleFishing, 4, 4)};
static const struct TiledFrames sTiledFrames_DarkAgentMaleJetPack = {sOutfitTiles_Male, &sOutfitMap_Male[14976]};
static const struct SpriteFrameImage sPicTable_DarkAgentMaleJetPack[] = {overworld_tiled_frames(sTiledFrames_DarkAgentMaleJetPack, 4, 4)};
static const struct TiledFrames sTiledFrames_DarkAgentMaleHoverboard = {sOutfitTiles_Male, &sOutfitMap_Male[15168]};
static const struct SpriteFrameImage sPicTable_DarkAgentMaleHoverboard[] = {overworld_tiled_frames(sTiledFrames_DarkAgentMaleHoverboard, 8, 8)};
static const struct TiledFrames sTiledFrames_DarkAgentFemaleNormal = {sOutfitTiles_Female, &sOutfitMap_Female[14080]};
static const struct SpriteFrameImage sPicTable_DarkAgentFemaleNormal[] = {overworld_tiled_frames(sTiledFrames_DarkAgentFemaleNormal, 4, 4)};
static const struct TiledFrames sTiledFrames_DarkAgentFemaleMachBike = {sOutfitTiles_Female, &sOutfitMap_Female[14368]};
static const struct SpriteFrameImage sPicTable_DarkAgentFemaleMachBike[] = {overworld_tiled_frames(sTiledFrames_DarkAgentFemaleMachBike, 4, 4)};
static const struct TiledFrames sTiledFrames_DarkAgentFemaleSurfing = {sOutfitTiles_Female, &sOutfitMap_Female[14512]};
static const struct SpriteFrameImage sPicTable_DarkAgentFemaleSurfing[] = {overworld_tiled_frames(sTiledFrames_DarkAgentFemaleSurfing, 4, 4)};
static const struct TiledFrames sTiledFrames_DarkAgentFemaleFieldMove = {sOutfitTiles_Female, &sOutfitMap_Female[14704]};
static const struct SpriteFrameImage sPicTable_DarkAgentFemaleFieldMove[] = {overworld_tiled_frames(sTiledFrames_DarkAgentFemaleFieldMove, 4, 4)};
static const struct TiledFrames sTiledFrames_DarkAgentFemaleFishing = {sOutfitTiles_Female, &sOutfitMap_Female[14784]};
static const struct SpriteFrameImage sPicTable_DarkAgentFemaleFishing[] = {overworld_tiled_frames(sTiledFrames_DarkAgentFemaleFishing, 4, 4)};
static const struct TiledFrames sTiledFrames_DarkAgentFemaleJetPack = {sOutfitTiles_Female, &sOutfitMap_Female[14976]};
static const struct SpriteFrameImage sPicTable_DarkAgentFemaleJetPack[] = {overworld_tiled_frames(sTiledFrames_DarkAgentFemaleJetPack, 4, 4)};
static const struct TiledFrames sTiledFrames_DarkAgentFemaleHoverboard = {sOutfitTiles_Female, &sOutfitMap_Female[15168]};
static const struct SpriteFrameImage sPicTable_DarkAgentFemaleHoverboard[] = {overworld_tiled_frames(sTiledFrames_DarkAgentFemaleHoverboard, 8, 8)};

// outfit by outfit: seven states of the boy, seven of the girl (enum OutfitState in outfit_menu.h)
static const struct ObjectEventGraphicsInfo sOutfitGraphicsInfos[NUM_OBJ_EVENT_GFX_OUTFITS] =
{
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_NEXUS_CAPE_MALE, 32, sAnimTable_BrendanMayNormal, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_NexusCapeMaleNormal),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_NEXUS_CAPE_MALE, 32, sAnimTable_Standard, TRACKS_BIKE_TIRE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_NexusCapeMaleMachBike),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_NEXUS_CAPE_MALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_NexusCapeMaleSurfing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_NEXUS_CAPE_MALE, 32, sAnimTable_FieldMove, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_NexusCapeMaleFieldMove),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_NEXUS_CAPE_MALE, 32, sAnimTable_Fishing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_NexusCapeMaleFishing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_NEXUS_CAPE_MALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_NexusCapeMaleJetPack),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_NEXUS_CAPE_MALE, 64, sAnimTable_Hoverboard, TRACKS_NONE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_NexusCapeMaleHoverboard),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_NEXUS_CAPE_FEMALE, 32, sAnimTable_BrendanMayNormal, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_NexusCapeFemaleNormal),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_NEXUS_CAPE_FEMALE, 32, sAnimTable_Standard, TRACKS_BIKE_TIRE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_NexusCapeFemaleMachBike),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_NEXUS_CAPE_FEMALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_NexusCapeFemaleSurfing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_NEXUS_CAPE_FEMALE, 32, sAnimTable_FieldMove, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_NexusCapeFemaleFieldMove),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_NEXUS_CAPE_FEMALE, 32, sAnimTable_Fishing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_NexusCapeFemaleFishing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_NEXUS_CAPE_FEMALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_NexusCapeFemaleJetPack),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_NEXUS_CAPE_FEMALE, 64, sAnimTable_Hoverboard, TRACKS_NONE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_NexusCapeFemaleHoverboard),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_EVERYDAY_MALE, 32, sAnimTable_BrendanMayNormal, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_EverydayMaleNormal),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_EVERYDAY_MALE, 32, sAnimTable_Standard, TRACKS_BIKE_TIRE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_EverydayMaleMachBike),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_EVERYDAY_MALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_EverydayMaleSurfing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_EVERYDAY_MALE, 32, sAnimTable_FieldMove, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_EverydayMaleFieldMove),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_EVERYDAY_MALE, 32, sAnimTable_Fishing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_EverydayMaleFishing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_EVERYDAY_MALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_EverydayMaleJetPack),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_EVERYDAY_MALE, 64, sAnimTable_Hoverboard, TRACKS_NONE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_EverydayMaleHoverboard),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_EVERYDAY_FEMALE, 32, sAnimTable_BrendanMayNormal, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_EverydayFemaleNormal),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_EVERYDAY_FEMALE, 32, sAnimTable_Standard, TRACKS_BIKE_TIRE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_EverydayFemaleMachBike),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_EVERYDAY_FEMALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_EverydayFemaleSurfing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_EVERYDAY_FEMALE, 32, sAnimTable_FieldMove, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_EverydayFemaleFieldMove),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_EVERYDAY_FEMALE, 32, sAnimTable_Fishing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_EverydayFemaleFishing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_EVERYDAY_FEMALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_EverydayFemaleJetPack),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_EVERYDAY_FEMALE, 64, sAnimTable_Hoverboard, TRACKS_NONE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_EverydayFemaleHoverboard),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_RIFT_RUNNER_MALE, 32, sAnimTable_BrendanMayNormal, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_RiftRunnerMaleNormal),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_RIFT_RUNNER_MALE, 32, sAnimTable_Standard, TRACKS_BIKE_TIRE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_RiftRunnerMaleMachBike),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_RIFT_RUNNER_MALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_RiftRunnerMaleSurfing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_RIFT_RUNNER_MALE, 32, sAnimTable_FieldMove, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_RiftRunnerMaleFieldMove),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_RIFT_RUNNER_MALE, 32, sAnimTable_Fishing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_RiftRunnerMaleFishing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_RIFT_RUNNER_MALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_RiftRunnerMaleJetPack),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_RIFT_RUNNER_MALE, 64, sAnimTable_Hoverboard, TRACKS_NONE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_RiftRunnerMaleHoverboard),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_RIFT_RUNNER_FEMALE, 32, sAnimTable_BrendanMayNormal, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_RiftRunnerFemaleNormal),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_RIFT_RUNNER_FEMALE, 32, sAnimTable_Standard, TRACKS_BIKE_TIRE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_RiftRunnerFemaleMachBike),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_RIFT_RUNNER_FEMALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_RiftRunnerFemaleSurfing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_RIFT_RUNNER_FEMALE, 32, sAnimTable_FieldMove, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_RiftRunnerFemaleFieldMove),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_RIFT_RUNNER_FEMALE, 32, sAnimTable_Fishing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_RiftRunnerFemaleFishing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_RIFT_RUNNER_FEMALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_RiftRunnerFemaleJetPack),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_RIFT_RUNNER_FEMALE, 64, sAnimTable_Hoverboard, TRACKS_NONE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_RiftRunnerFemaleHoverboard),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_STAR_WALKER_MALE, 32, sAnimTable_BrendanMayNormal, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_StarWalkerMaleNormal),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_STAR_WALKER_MALE, 32, sAnimTable_Standard, TRACKS_BIKE_TIRE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_StarWalkerMaleMachBike),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_STAR_WALKER_MALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_StarWalkerMaleSurfing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_STAR_WALKER_MALE, 32, sAnimTable_FieldMove, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_StarWalkerMaleFieldMove),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_STAR_WALKER_MALE, 32, sAnimTable_Fishing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_StarWalkerMaleFishing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_STAR_WALKER_MALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_StarWalkerMaleJetPack),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_STAR_WALKER_MALE, 64, sAnimTable_Hoverboard, TRACKS_NONE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_StarWalkerMaleHoverboard),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_STAR_WALKER_FEMALE, 32, sAnimTable_BrendanMayNormal, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_StarWalkerFemaleNormal),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_STAR_WALKER_FEMALE, 32, sAnimTable_Standard, TRACKS_BIKE_TIRE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_StarWalkerFemaleMachBike),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_STAR_WALKER_FEMALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_StarWalkerFemaleSurfing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_STAR_WALKER_FEMALE, 32, sAnimTable_FieldMove, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_StarWalkerFemaleFieldMove),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_STAR_WALKER_FEMALE, 32, sAnimTable_Fishing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_StarWalkerFemaleFishing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_STAR_WALKER_FEMALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_StarWalkerFemaleJetPack),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_STAR_WALKER_FEMALE, 64, sAnimTable_Hoverboard, TRACKS_NONE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_StarWalkerFemaleHoverboard),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_FROST_NOVA_MALE, 32, sAnimTable_BrendanMayNormal, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_FrostNovaMaleNormal),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_FROST_NOVA_MALE, 32, sAnimTable_Standard, TRACKS_BIKE_TIRE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_FrostNovaMaleMachBike),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_FROST_NOVA_MALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_FrostNovaMaleSurfing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_FROST_NOVA_MALE, 32, sAnimTable_FieldMove, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_FrostNovaMaleFieldMove),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_FROST_NOVA_MALE, 32, sAnimTable_Fishing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_FrostNovaMaleFishing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_FROST_NOVA_MALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_FrostNovaMaleJetPack),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_FROST_NOVA_MALE, 64, sAnimTable_Hoverboard, TRACKS_NONE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_FrostNovaMaleHoverboard),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_FROST_NOVA_FEMALE, 32, sAnimTable_BrendanMayNormal, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_FrostNovaFemaleNormal),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_FROST_NOVA_FEMALE, 32, sAnimTable_Standard, TRACKS_BIKE_TIRE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_FrostNovaFemaleMachBike),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_FROST_NOVA_FEMALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_FrostNovaFemaleSurfing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_FROST_NOVA_FEMALE, 32, sAnimTable_FieldMove, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_FrostNovaFemaleFieldMove),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_FROST_NOVA_FEMALE, 32, sAnimTable_Fishing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_FrostNovaFemaleFishing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_FROST_NOVA_FEMALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_FrostNovaFemaleJetPack),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_FROST_NOVA_FEMALE, 64, sAnimTable_Hoverboard, TRACKS_NONE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_FrostNovaFemaleHoverboard),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_DARK_AGENT_MALE, 32, sAnimTable_BrendanMayNormal, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_DarkAgentMaleNormal),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_DARK_AGENT_MALE, 32, sAnimTable_Standard, TRACKS_BIKE_TIRE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_DarkAgentMaleMachBike),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_DARK_AGENT_MALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_DarkAgentMaleSurfing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_DARK_AGENT_MALE, 32, sAnimTable_FieldMove, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_DarkAgentMaleFieldMove),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_DARK_AGENT_MALE, 32, sAnimTable_Fishing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_DarkAgentMaleFishing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_DARK_AGENT_MALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_DarkAgentMaleJetPack),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_DARK_AGENT_MALE, 64, sAnimTable_Hoverboard, TRACKS_NONE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_DarkAgentMaleHoverboard),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_DARK_AGENT_FEMALE, 32, sAnimTable_BrendanMayNormal, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_DarkAgentFemaleNormal),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_DARK_AGENT_FEMALE, 32, sAnimTable_Standard, TRACKS_BIKE_TIRE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_DarkAgentFemaleMachBike),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_DARK_AGENT_FEMALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_DarkAgentFemaleSurfing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_DARK_AGENT_FEMALE, 32, sAnimTable_FieldMove, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_DarkAgentFemaleFieldMove),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_DARK_AGENT_FEMALE, 32, sAnimTable_Fishing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_DarkAgentFemaleFishing),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_DARK_AGENT_FEMALE, 32, sAnimTable_Surfing, TRACKS_FOOT, OBJ_EVENT_PAL_TAG_NONE, sPicTable_DarkAgentFemaleJetPack),
    OUTFIT_INFO(OBJ_EVENT_PAL_TAG_DARK_AGENT_FEMALE, 64, sAnimTable_Hoverboard, TRACKS_NONE, OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION, sPicTable_DarkAgentFemaleHoverboard),
};
