# SkyVista Lab

عمارة SkyVista الحقيقية (من ملف Blender) + hover على الأدوار + تقريب بالكاميرا.

    npm install
    npm run dev   # http://localhost:3000

- Hover على أي دور: بيتلوّن ذهبي وبيظهر اسمه. الشريط الجانبي بيتزامن معاه.
- Click: الكاميرا بتقرّب على الدور (GSAP)، وباقي الأدوار بتبهت. Esc أو زر الرجوع يرجّعك.
- `public/models/skyvista-tower.glb`: 40 دور (Floor_01…Floor_40) + Static_Base (البوديوم والقلب والبحر). حوالي 1.4MB.
- `lib/tower.ts`: أرقام الموديل (ارتفاع الدور 3.25م، أول بلاطة 6.32م) ومواضع الكاميرا.
- `components/Floor.tsx`: بيلوّن ويبهّت الدور. `components/Scene.tsx`: تحميل الـ GLB والكاميرا.

- الدور 1 ← "شوف شقة A من جوه": عرض 3D من فوق (`components/ApartmentViewer.tsx` + `public/models/apt-F01-A.glb`).
- لتعديل الفرش: افتح `tools/SkyVista-interior.blend` وشغّل `tools/furnish_f01a.py` من تبويب Scripting (بيبني الفرش ويصدّر الـ GLB).

## لو عدّلت الموديل في Blender
    python tools/export_blender.py   # محتاج: pip install bpy، وملف SkyVista.blend جنب السكريبت
السكريبت بيدمج كل دور في mesh واحد ويستبعد Apartment footprint (الإنتيريور هييجي بملفات منفصلة لكل شقة).
"# testing-3d-model" 
