# خلاصة بحث Salla Theme

يعتمد ثيم Salla Twilight على مستودع GitHub مرتبط بحساب الشريك، ويضم ملف `twilight.json` في جذر المشروع لتعريف اسم الثيم، المزايا، الإعدادات، والمكونات القابلة للإضافة من لوحة الشريك.

## workflow التطوير

يتم إنشاء أو استيراد الثيم من Salla Partners Portal، ثم استنساخ المستودع محليًا وتشغيل:

```bash
pnpm install
pnpm production
# أو للمعاينة الحية عبر Salla CLI:
salla theme preview
```

تستخدم Salla بنية `src/views` لقوالب Twig، و`src/assets/styles` للـ SCSS، و`src/assets/js` للجافاسكربت، ثم تُبنى الأصول إلى مجلد `public`.

## بنية مهمة من Raed

- `src/views/layouts/master.twig`: التخطيط العام وتحميل الأصول والترويسة والذيل.
- `src/views/components/header/header.twig`: الترويسة، الشعار، البحث، القائمة، حساب المستخدم، والسلة.
- `src/views/pages/index.twig`: الصفحة الرئيسية تعرض مكونات الصفحة عبر `{% component home %}`.
- `src/views/components/home/*`: مكونات الصفحة الرئيسية.
- `src/assets/styles/04-components/home-blocks.scss`: أنماط معظم مكونات الصفحة الرئيسية.
- `twilight.json`: تعريف المزايا والإعدادات والمكونات.

## اتجاه التصميم المطلوب

الثيم الجديد سيكون لمتجر إلكترونيات باسم مقترح: **Zodqi Pulse**. الهوية مستلهمة من الشعار: خلفية داكنة/معدنية، أبيض عالي التباين، ولمسة أحمر قوية. المنتجات تشمل الإنتركوم كمنتج رئيسي، مع الكابلات، البطاريات، المراوح، الإنارة، السماعات، معدات الطاقة، أجهزة الطوارئ، وغيرها.
