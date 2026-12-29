Last updated: 2026-12-04

# مكتبة mediapy للغة APL

مكتبة mediapy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mediapy`.

## التثبيت

```
عمار مكتبة تحميل mediapy
```

أو من داخل مشروعك:

```apl
استورد mediapy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mediapy`، فلازم تكون متسطبة:

```
pip install mediapy
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 40، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميديابي_إلى_رجب` | `mediapy.to_rgb` | دالة |
| `ميديابي_إلى_عشري_01` | `mediapy.to_float01` | دالة |
| `ميديابي_إلى_نوع` | `mediapy.to_type` | دالة |
| `ميديابي_إلى_وينت_8` | `mediapy.to_uint8` | دالة |
| `ميديابي_اقرأ_فيديو` | `mediapy.read_video` | دالة |
| `ميديابي_اقرأ_كونتينتس` | `mediapy.read_contents` | دالة |
| `ميديابي_اقرأ_يماج` | `mediapy.read_image` | دالة |
| `ميديابي_اكتب_فيديو` | `mediapy.write_video` | دالة |
| `ميديابي_اكتب_يماج` | `mediapy.write_image` | دالة |
| `ميديابي_ديكومبريس_فيديو` | `mediapy.decompress_video` | دالة |
| `ميديابي_ديكومبريس_يماج` | `mediapy.decompress_image` | دالة |
| `ميديابي_رجب_فروم_يكبكر` | `mediapy.rgb_from_ycbcr` | دالة |
| `ميديابي_رجب_فروم_يوف` | `mediapy.rgb_from_yuv` | دالة |
| `ميديابي_ريسيز_فيديو` | `mediapy.resize_video` | دالة |
| `ميديابي_ريسيز_يماج` | `mediapy.resize_image` | دالة |
| `ميديابي_شو_فيديو` | `mediapy.show_video` | دالة |
| `ميديابي_شو_فيديوس` | `mediapy.show_videos` | دالة |
| `ميديابي_شو_يماج` | `mediapy.show_image` | دالة |
| `ميديابي_شو_يماجيس` | `mediapy.show_images` | دالة |
| `ميديابي_ضبط_أقصى_اوتبوت_هيغت` | `mediapy.set_max_output_height` | دالة |
| `ميديابي_ضبط_اوتبوت_هيغت` | `mediapy.set_output_height` | دالة |
| `ميديابي_ضبط_شو_ساف_دير` | `mediapy.set_show_save_dir` | دالة |
| `ميديابي_ضبط_فمبيج` | `mediapy.set_ffmpeg` | دالة |
| `ميديابي_فيديو_ريدير` | `mediapy.VideoReader` | دالة |
| `ميديابي_فيديو_ريدير_أغلق` | `mediapy.VideoReader.close` | دالة |
| `ميديابي_فيديو_ريدير_اقرأ` | `mediapy.VideoReader.read` | دالة |
| `ميديابي_فيديو_ميتاداتا` | `mediapy.VideoMetadata` | دالة |
| `ميديابي_فيديو_هل_افيلابل` | `mediapy.video_is_available` | دالة |
| `ميديابي_فيديو_وريتير` | `mediapy.VideoWriter` | دالة |
| `ميديابي_فيديو_وريتير_أضف_يماج` | `mediapy.VideoWriter.add_image` | دالة |
| `ميديابي_فيديو_وريتير_أغلق` | `mediapy.VideoWriter.close` | دالة |
| `ميديابي_كولور_رامب` | `mediapy.color_ramp` | دالة |
| `ميديابي_كومبار_يماجيس` | `mediapy.compare_images` | دالة |
| `ميديابي_كومبريس_فيديو` | `mediapy.compress_video` | دالة |
| `ميديابي_كومبريس_يماج` | `mediapy.compress_image` | دالة |
| `ميديابي_موفينج_سيركل` | `mediapy.moving_circle` | دالة |
| `ميديابي_هتمل_فروم_كومبريسيد_فيديو` | `mediapy.html_from_compressed_video` | دالة |
| `ميديابي_هتمل_فروم_كومبريسيد_يماج` | `mediapy.html_from_compressed_image` | دالة |
| `ميديابي_يكبكر_فروم_رجب` | `mediapy.ycbcr_from_rgb` | دالة |
| `ميديابي_يوف_فروم_رجب` | `mediapy.yuv_from_rgb` | دالة |
