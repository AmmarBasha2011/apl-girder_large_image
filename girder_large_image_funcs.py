"""مولّد تلقائياً — مكتبة girder_large_image لـ APL.

مكتبة girder_large_image للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية girder_large_image، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GIRDER_LARGE_IMAGE_FUNCS = {
    "جيردير_لارج_يماج_أضف_سيتينجس_إلى_إعداد": "girder_large_image.addSettingsToConfig",
    "جيردير_لارج_يماج_احذف_ثومبنيلس": "girder_large_image.removeThumbnails",
    "جيردير_لارج_يماج_ادجوست_إعداد_فور_وسير": "girder_large_image.adjustConfigForUser",
    "جيردير_لارج_يماج_باتش_ماونت": "girder_large_image.patchMount",
    "جيردير_لارج_يماج_بريبار_انسخ_عنصر": "girder_large_image.prepareCopyItem",
    "جيردير_لارج_يماج_تشيك_فور_فلات_لارج_يماج": "girder_large_image.checkForFlatLargeImage",
    "جيردير_لارج_يماج_تشيك_فور_لارج_يماج_فيليس": "girder_large_image.checkForLargeImageFiles",
    "جيردير_لارج_يماج_تشيك_فور_ميرج_ديكوم": "girder_large_image.checkForMergeDicom",
    "جيردير_لارج_يماج_جيردير_تيليساورك_جلب_جيردير_تيل_ساورك": "girder_large_image.girder_tilesource.getGirderTileSource",
    "جيردير_لارج_يماج_جيردير_تيليساورك_جلب_جيردير_تيل_ساورك_اسم": "girder_large_image.girder_tilesource.getGirderTileSourceName",
    "جيردير_لارج_يماج_جيردير_تيليساورك_جيردير_تيل_ساورك": "girder_large_image.girder_tilesource.GirderTileSource",
    "جيردير_لارج_يماج_جيردير_تيليساورك_جيردير_تيل_ساورك_جلب_LRU_هاش": "girder_large_image.girder_tilesource.GirderTileSource.getLRUHash",
    "جيردير_لارج_يماج_جيردير_تيليساورك_جيردير_تيل_ساورك_جلب_حالة": "girder_large_image.girder_tilesource.GirderTileSource.getState",
    "جيردير_لارج_يماج_جيردير_تيليساورك_جيردير_تيل_ساورك_مي_هاف_ادجاسينت_فيليس": "girder_large_image.girder_tilesource.GirderTileSource.mayHaveAdjacentFiles",
    "جيردير_لارج_يماج_جيردير_تيليساورك_حمّل_جيردير_تيل_ساورسيس": "girder_large_image.girder_tilesource.loadGirderTileSources",
    "جيردير_لارج_يماج_ريست_أضف_سيستيم_يندبوينتس": "girder_large_image.rest.addSystemEndpoints",
    "جيردير_لارج_يماج_ريست_بوت_YAML_إعداد_ملف": "girder_large_image.rest.putYAMLConfigFile",
    "جيردير_لارج_يماج_ريست_بوت_وسير_YAML_إعداد_ملف": "girder_large_image.rest.putUserYAMLConfigFile",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك": "girder_large_image.rest.tiles.TilesItemResource",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_أضف_تيليس_ثومبنيلس": "girder_large_image.rest.tiles.TilesItemResource.addTilesThumbnails",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_إنشاء_تيليس": "girder_large_image.rest.tiles.TilesItemResource.createTiles",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_احذف_تيليس": "girder_large_image.rest.tiles.TilesItemResource.deleteTiles",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_احذف_تيليس_ثومبنيلس": "girder_large_image.rest.tiles.TilesItemResource.deleteTilesThumbnails",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_تيل_فراميس": "girder_large_image.rest.tiles.TilesItemResource.tileFrames",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_تيل_فراميس_كواد_معلومات": "girder_large_image.rest.tiles.TilesItemResource.tileFramesQuadInfo",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_جلب_DZI_تيل": "girder_large_image.rest.tiles.TilesItemResource.getDZITile",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_جلب_DZI_معلومات": "girder_large_image.rest.tiles.TilesItemResource.getDZIInfo",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_جلب_اسوسياتيد_يماج": "girder_large_image.rest.tiles.TilesItemResource.getAssociatedImage",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_جلب_اسوسياتيد_يماج_ميتاداتا": "girder_large_image.rest.tiles.TilesItemResource.getAssociatedImageMetadata",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_جلب_اسوسياتيد_يماجيس_قائمة": "girder_large_image.rest.tiles.TilesItemResource.getAssociatedImagesList",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_جلب_باند_ينفورماتيون": "girder_large_image.rest.tiles.TilesItemResource.getBandInformation",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_جلب_تيست_تيل": "girder_large_image.rest.tiles.TilesItemResource.getTestTile",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_جلب_تيست_تيليس_معلومات": "girder_large_image.rest.tiles.TilesItemResource.getTestTilesInfo",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_جلب_تيل": "girder_large_image.rest.tiles.TilesItemResource.getTile",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_جلب_تيل_ويث_فرام": "girder_large_image.rest.tiles.TilesItemResource.getTileWithFrame",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_جلب_تيليس_بيكسيل": "girder_large_image.rest.tiles.TilesItemResource.getTilesPixel",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_جلب_تيليس_ثومبنيل": "girder_large_image.rest.tiles.TilesItemResource.getTilesThumbnail",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_جلب_تيليس_ريجيون": "girder_large_image.rest.tiles.TilesItemResource.getTilesRegion",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_جلب_تيليس_معلومات": "girder_large_image.rest.tiles.TilesItemResource.getTilesInfo",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_جلب_هيستوجرام": "girder_large_image.rest.tiles.TilesItemResource.getHistogram",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_جلب_ينتيرنال_ميتاداتا": "girder_large_image.rest.tiles.TilesItemResource.getInternalMetadata",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_قائمة_تيليس_ثومبنيلس": "girder_large_image.rest.tiles.TilesItemResource.listTilesThumbnails",
    "جيردير_لارج_يماج_ريست_تيليس_تيليس_عنصر_ريساورك_كونفيرت_يماج": "girder_large_image.rest.tiles.TilesItemResource.convertImage",
    "جيردير_لارج_يماج_ريست_جلب_YAML_إعداد_ملف": "girder_large_image.rest.getYAMLConfigFile",
    "جيردير_لارج_يماج_ريست_جلب_وسير_YAML_إعداد_ملف": "girder_large_image.rest.getUserYAMLConfigFile",
    "جيردير_لارج_يماج_ريست_عنصر_ميتا_ينتيرنال_ميتاداتا_عنصر_ريساورك": "girder_large_image.rest.item_meta.InternalMetadataItemResource",
    "جيردير_لارج_يماج_ريست_عنصر_ميتا_ينتيرنال_ميتاداتا_عنصر_ريساورك_احذف_ميتاداتا_مفتاح": "girder_large_image.rest.item_meta.InternalMetadataItemResource.deleteMetadataKey",
    "جيردير_لارج_يماج_ريست_عنصر_ميتا_ينتيرنال_ميتاداتا_عنصر_ريساورك_جلب_ميتاداتا_مفتاح": "girder_large_image.rest.item_meta.InternalMetadataItemResource.getMetadataKey",
    "جيردير_لارج_يماج_ريست_عنصر_ميتا_ينتيرنال_ميتاداتا_عنصر_ريساورك_حدّث_ميتاداتا_مفتاح": "girder_large_image.rest.item_meta.InternalMetadataItemResource.updateMetadataKey",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_إنشاء_ثومبنيلس_جوب": "girder_large_image.rest.large_image_resource.createThumbnailsJob",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_إنشاء_ثومبنيلس_جوب_تاسك": "girder_large_image.rest.large_image_resource.createThumbnailsJobTask",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_إنشاء_ثومبنيلس_جوب_ثريد": "girder_large_image.rest.large_image_resource.createThumbnailsJobThread",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_إنشاء_ثومبنيلس_جوب_سجل": "girder_large_image.rest.large_image_resource.createThumbnailsJobLog",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_كورسور_التالي_ور_لاشيء": "girder_large_image.rest.large_image_resource.cursorNextOrNone",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_لارج_يماج_ريساورك": "girder_large_image.rest.large_image_resource.LargeImageResource",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_لارج_يماج_ريساورك_إعداد_ريبلاك": "girder_large_image.rest.large_image_resource.LargeImageResource.configReplace",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_لارج_يماج_ريساورك_إعداد_فاليدات": "girder_large_image.rest.large_image_resource.LargeImageResource.configValidate",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_لارج_يماج_ريساورك_إعداد_فورمات": "girder_large_image.rest.large_image_resource.LargeImageResource.configFormat",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_لارج_يماج_ريساورك_إنشاء_ثومبنيلس": "girder_large_image.rest.large_image_resource.LargeImageResource.createThumbnails",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_لارج_يماج_ريساورك_إنشاء_لارج_يماجيس": "girder_large_image.rest.large_image_resource.LargeImageResource.createLargeImages",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_لارج_يماج_ريساورك_احذف_اسوسياتيد_يماجيس": "girder_large_image.rest.large_image_resource.LargeImageResource.deleteAssociatedImages",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_لارج_يماج_ريساورك_احذف_ثومبنيلس": "girder_large_image.rest.large_image_resource.LargeImageResource.deleteThumbnails",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_لارج_يماج_ريساورك_احذف_هيستوجرامس": "girder_large_image.rest.large_image_resource.LargeImageResource.deleteHistograms",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_لارج_يماج_ريساورك_احذف_ينكومبليت_تيليس": "girder_large_image.rest.large_image_resource.LargeImageResource.deleteIncompleteTiles",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_لارج_يماج_ريساورك_جلب_بوبليك_سيتينجس": "girder_large_image.rest.large_image_resource.LargeImageResource.getPublicSettings",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_لارج_يماج_ريساورك_ذاكرة_مؤقتة_امسح": "girder_large_image.rest.large_image_resource.LargeImageResource.cacheClear",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_لارج_يماج_ريساورك_ذاكرة_مؤقتة_معلومات": "girder_large_image.rest.large_image_resource.LargeImageResource.cacheInfo",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_لارج_يماج_ريساورك_عدد_اسوسياتيد_يماجيس": "girder_large_image.rest.large_image_resource.LargeImageResource.countAssociatedImages",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_لارج_يماج_ريساورك_عدد_ثومبنيلس": "girder_large_image.rest.large_image_resource.LargeImageResource.countThumbnails",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_لارج_يماج_ريساورك_عدد_هيستوجرامس": "girder_large_image.rest.large_image_resource.LargeImageResource.countHistograms",
    "جيردير_لارج_يماج_ريست_لارج_يماج_ريساورك_لارج_يماج_ريساورك_قائمة_ساورسيس": "girder_large_image.rest.large_image_resource.LargeImageResource.listSources",
    "جيردير_لارج_يماج_فاليدات_افتراضي_فيوير": "girder_large_image.validateDefaultViewer",
    "جيردير_لارج_يماج_فاليدات_بولين": "girder_large_image.validateBoolean",
    "جيردير_لارج_يماج_فاليدات_بولين_ور_ICC_ينتينت": "girder_large_image.validateBooleanOrICCIntent",
    "جيردير_لارج_يماج_فاليدات_بولين_ور_كل": "girder_large_image.validateBooleanOrAll",
    "جيردير_لارج_يماج_فاليدات_فولدير": "girder_large_image.validateFolder",
    "جيردير_لارج_يماج_فاليدات_قاموس_ور_JSON": "girder_large_image.validateDictOrJSON",
    "جيردير_لارج_يماج_فاليدات_نونيجاتيف_ينتيجير": "girder_large_image.validateNonnegativeInteger",
    "جيردير_لارج_يماج_كونستانتس_بلوجين_سيتينجس": "girder_large_image.constants.PluginSettings",
    "جيردير_لارج_يماج_لارج_يماج_بلوجين": "girder_large_image.LargeImagePlugin",
    "جيردير_لارج_يماج_لارج_يماج_بلوجين_حمّل": "girder_large_image.LargeImagePlugin.load",
    "جيردير_لارج_يماج_لودموديلكاتش_حمّل_موديل": "girder_large_image.loadmodelcache.loadModel",
    "جيردير_لارج_يماج_لودموديلكاتش_ينفاليدات_حمّل_موديل_ذاكرة_مؤقتة": "girder_large_image.loadmodelcache.invalidateLoadModelCache",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر": "girder_large_image.models.image_item.ImageItem",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر_إنشاء_يماج_عنصر": "girder_large_image.models.image_item.ImageItem.createImageItem",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر_احذف": "girder_large_image.models.image_item.ImageItem.delete",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر_احذف_ثومبنيل_فيليس": "girder_large_image.models.image_item.ImageItem.removeThumbnailFiles",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر_تشيك_فور_دوكومينت_DB": "girder_large_image.models.image_item.ImageItem.checkForDocumentDB",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر_تيل_ساورك": "girder_large_image.models.image_item.ImageItem.tileSource",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر_تيل_فراميس": "girder_large_image.models.image_item.ImageItem.tileFrames",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر_جلب_اسوسياتيد_يماج": "girder_large_image.models.image_item.ImageItem.getAssociatedImage",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر_جلب_اسوسياتيد_يماجيس_قائمة": "girder_large_image.models.image_item.ImageItem.getAssociatedImagesList",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر_جلب_اند_ذاكرة_مؤقتة_يماج_ور_بيانات_شغّل": "girder_large_image.models.image_item.ImageItem.getAndCacheImageOrDataRun",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر_جلب_باند_ينفورماتيون": "girder_large_image.models.image_item.ImageItem.getBandInformation",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر_جلب_بيكسيل": "girder_large_image.models.image_item.ImageItem.getPixel",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر_جلب_تيل": "girder_large_image.models.image_item.ImageItem.getTile",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر_جلب_ثومبنيل": "girder_large_image.models.image_item.ImageItem.getThumbnail",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر_جلب_ريجيون": "girder_large_image.models.image_item.ImageItem.getRegion",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر_جلب_ميتاداتا": "girder_large_image.models.image_item.ImageItem.getMetadata",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر_جلب_ينتيرنال_ميتاداتا": "girder_large_image.models.image_item.ImageItem.getInternalMetadata",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر_ذاكرة_مؤقتة_ساف_بيانات_ماناجيمينت": "girder_large_image.models.image_item.ImageItem.cacheSaveDataManagement",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر_كونفيرت_يماج": "girder_large_image.models.image_item.ImageItem.convertImage",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر_مي_هاف_ادجاسينت_فيليس": "girder_large_image.models.image_item.ImageItem.mayHaveAdjacentFiles",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر_هيستوجرام": "girder_large_image.models.image_item.ImageItem.histogram",
    "جيردير_لارج_يماج_موديلس_يماج_عنصر_يماج_عنصر_ينيتياليز": "girder_large_image.models.image_item.ImageItem.initialize",
    "جيردير_لارج_يماج_ميتاداتا_سيرتش_هاندلير": "girder_large_image.metadataSearchHandler",
    "جيردير_لارج_يماج_هاندل_احذف_ملف": "girder_large_image.handleRemoveFile",
    "جيردير_لارج_يماج_هاندل_انسخ_عنصر": "girder_large_image.handleCopyItem",
    "جيردير_لارج_يماج_هاندل_سيتينج_ساف": "girder_large_image.handleSettingSave",
    "جيردير_لارج_يماج_هاندل_ملف_ساف": "girder_large_image.handleFileSave",
    "جيردير_لارج_يماج_وسير_بريفات_فولدير": "girder_large_image.userPrivateFolder",
    "جيردير_لارج_يماج_وسير_يامل_إعداد_ملف": "girder_large_image.userYamlConfigFile",
    "جيردير_لارج_يماج_وسير_يامل_إعداد_ملف_اكتب": "girder_large_image.userYamlConfigFileWrite",
    "جيردير_لارج_يماج_ونبيند_جيردير_يفينتس_حسب_هاندلير_اسم": "girder_large_image.unbindGirderEventsByHandlerName",
    "جيردير_لارج_يماج_يامل_إعداد_ملف": "girder_large_image.yamlConfigFile",
    "جيردير_لارج_يماج_يامل_إعداد_ملف_اكتب": "girder_large_image.yamlConfigFileWrite",
}

GIRDER_LARGE_IMAGE_CONSTS = {
    "جيردير_لارج_يماج_كونستانتس_بلوجين_سيتينجس_LARGE_IMAGE_AUTO_SET": "girder_large_image.constants.PluginSettings.LARGE_IMAGE_AUTO_SET",
    "جيردير_لارج_يماج_كونستانتس_بلوجين_سيتينجس_LARGE_IMAGE_ICC_كوريكتيون": "girder_large_image.constants.PluginSettings.LARGE_IMAGE_ICC_CORRECTION",
    "جيردير_لارج_يماج_كونستانتس_بلوجين_سيتينجس_LARGE_IMAGE_MAX_SMALL_IMAGE_SIZE": "girder_large_image.constants.PluginSettings.LARGE_IMAGE_MAX_SMALL_IMAGE_SIZE",
    "جيردير_لارج_يماج_كونستانتس_بلوجين_سيتينجس_LARGE_IMAGE_MAX_ثومبنيل_FILES": "girder_large_image.constants.PluginSettings.LARGE_IMAGE_MAX_THUMBNAIL_FILES",
    "جيردير_لارج_يماج_كونستانتس_بلوجين_سيتينجس_LARGE_IMAGE_MERGE_DICOM": "girder_large_image.constants.PluginSettings.LARGE_IMAGE_MERGE_DICOM",
    "جيردير_لارج_يماج_كونستانتس_بلوجين_سيتينجس_LARGE_IMAGE_SHOW_EXTRA": "girder_large_image.constants.PluginSettings.LARGE_IMAGE_SHOW_EXTRA",
    "جيردير_لارج_يماج_كونستانتس_بلوجين_سيتينجس_LARGE_IMAGE_SHOW_EXTRA_ADMIN": "girder_large_image.constants.PluginSettings.LARGE_IMAGE_SHOW_EXTRA_ADMIN",
    "جيردير_لارج_يماج_كونستانتس_بلوجين_سيتينجس_LARGE_IMAGE_SHOW_EXTRA_بوبليك": "girder_large_image.constants.PluginSettings.LARGE_IMAGE_SHOW_EXTRA_PUBLIC",
    "جيردير_لارج_يماج_كونستانتس_بلوجين_سيتينجس_LARGE_IMAGE_SHOW_ITEM_EXTRA": "girder_large_image.constants.PluginSettings.LARGE_IMAGE_SHOW_ITEM_EXTRA",
    "جيردير_لارج_يماج_كونستانتس_بلوجين_سيتينجس_LARGE_IMAGE_SHOW_ITEM_EXTRA_ADMIN": "girder_large_image.constants.PluginSettings.LARGE_IMAGE_SHOW_ITEM_EXTRA_ADMIN",
    "جيردير_لارج_يماج_كونستانتس_بلوجين_سيتينجس_LARGE_IMAGE_SHOW_ITEM_EXTRA_بوبليك": "girder_large_image.constants.PluginSettings.LARGE_IMAGE_SHOW_ITEM_EXTRA_PUBLIC",
    "جيردير_لارج_يماج_كونستانتس_بلوجين_سيتينجس_LARGE_IMAGE_SHOW_ثومبنيلس": "girder_large_image.constants.PluginSettings.LARGE_IMAGE_SHOW_THUMBNAILS",
    "جيردير_لارج_يماج_كونستانتس_بلوجين_سيتينجس_LARGE_IMAGE_SHOW_فيوير": "girder_large_image.constants.PluginSettings.LARGE_IMAGE_SHOW_VIEWER",
    "جيردير_لارج_يماج_كونستانتس_بلوجين_سيتينجس_LARGE_IMAGE_إعداد_فولدير": "girder_large_image.constants.PluginSettings.LARGE_IMAGE_CONFIG_FOLDER",
    "جيردير_لارج_يماج_كونستانتس_بلوجين_سيتينجس_LARGE_IMAGE_افتراضي_فيوير": "girder_large_image.constants.PluginSettings.LARGE_IMAGE_DEFAULT_VIEWER",
    "جيردير_لارج_يماج_كونستانتس_بلوجين_سيتينجس_LARGE_IMAGE_نوتيفيكاتيون_تدفق_فالباك": "girder_large_image.constants.PluginSettings.LARGE_IMAGE_NOTIFICATION_STREAM_FALLBACK",
    "جيردير_لارج_يماج_لارج_يماج_بلوجين_ديسبلي_NAME": "girder_large_image.LargeImagePlugin.DISPLAY_NAME",
    "جيردير_لارج_يماج_لارج_يماج_بلوجين_كلينت_ساورك_PATH": "girder_large_image.LargeImagePlugin.CLIENT_SOURCE_PATH",
}

IMPORT_MODULES = ['girder_large_image', 'girder_large_image.constants', 'girder_large_image.girder_tilesource', 'girder_large_image.loadmodelcache', 'girder_large_image.models.image_item', 'girder_large_image.rest', 'girder_large_image.rest.item_meta', 'girder_large_image.rest.large_image_resource', 'girder_large_image.rest.tiles']
IMPORT_CHECK = r"(?<![\w.])(?:girder_large_image)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GIRDER_LARGE_IMAGE_HELP = [
    "# girder_large_image - مكتبة girder_large_image للغة APL",
]

_GIRDER_LARGE_IMAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _girder_large_image_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GIRDER_LARGE_IMAGE_CONSTS:
        return GIRDER_LARGE_IMAGE_CONSTS[word]
    if word in GIRDER_LARGE_IMAGE_FUNCS:
        return GIRDER_LARGE_IMAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GIRDER_LARGE_IMAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GIRDER_LARGE_IMAGE_TOKEN.sub(_girder_large_image_replace, text)
