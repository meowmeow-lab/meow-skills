# 可复用提示词骨架

替换尖括号字段、删除无关段落后再提交工具，不把模板原样发去生图。中英文均可；不要求每轮用完全部模板。

## 1. 角色文字描述卡

```text
角色 / 本轮目标：<名称；设计真人版本或沿用已有真人>
目标媒介：<真实摄影 / 写实 CG / 半写实>
身份：<脸型、眼形、眉鼻唇、气质与表情>
眼睛：<虹膜颜色、真实纹理>
头发：<色调、刘海、层次、长度、发量>
肤色与质感：<明度、底调、微纹理>
比例与姿态：<本轮选择>
本轮锁定 / 本轮可改：<分别列出>
参考分工：<逐图说明借什么与不借什么>
尚不明确：<真正需要补充的信息>
```

## 2. 从动漫角色确定真人脸

```text
Create a photorealistic head-and-shoulders portrait: a live-action
interpretation of the character in Image 1.
Image 1 provides character cues ONLY: <hair, eyes, facial shape,
expression>. Translate these into believable human anatomy, without
anime eye size, line art or flat shading.
<If present: Image 2 is a photography reference ONLY. Borrow its
lighting, skin texture and framing, not its person's face or outfit.>

Face: <specific observable features and expression>.
Hair: <style, hue, length>. Eyes: <colour>, natural iris detail,
moisture and catchlights. Skin: <tone>, natural fine texture.
Wardrobe: <requested simple reference clothing>.
Background: <neutral reference background or requested portrait mood>.
Lighting: <selected photographic treatment>.
Keep the whole face clear and unobstructed.

AVOID (instructions only; do not render these words): anime rendering,
drawn features, doll-like skin, <specific reference leakage>.
```

## 3. 同一人的多视图设定表

```text
Create a photorealistic character reference sheet of the SAME person
as Image 1, the face and hair identity anchor.
<If present: Image 2 is the body proportion and hair-length anchor.>
Keep facial structure, eye colour, hairline, hairstyle and skin
undertone consistent: one person in multiple views.
Show <selected portrait views>, <selected full-body views>, and
<necessary eye / hair / skin detail crops>.
Wardrobe: <simple consistent outfit>. Accessories: <specified / none>.
Pose: neutral and relaxed. Lighting: even neutral studio light.
Background: <consistent backdrop>.
<Only if requested: layout and exact labels, without card branding.>
Show the entire head and complete feet in each full-body view.
AVOID (do not render as text): different people across panels,
inconsistent hair length, <unwanted accessories>, anime style.
```

## 4. 从身份参考到摄影成片

下面是四图示例；只有三图时合并必要角色并重新编号，不引用不存在的图。

```text
Create a full-body photorealistic editorial photograph.
Image 1 is the FACE AND HAIR anchor: preserve this specific person's
facial structure, <eyes>, <hair> and <skin undertone>.
Image 2 is the BODY / REFERENCE SHEET anchor: use its proportions
and hair length, not its panel layout or labels.
Image 3 is the COSTUME BLUEPRINT ONLY: copy the visible garment
structure and specified accessories, not its anime face or white background.
Image 4 is the ATMOSPHERE reference ONLY: borrow <setting / wings /
petal effects>, without text, logo or numbers.

Costume, translated into physical fabrics:
Neck and shoulders: <structure, coverage, trim>.
Bodice: <construction, neckline, fastening, counted details>.
Waist: <belt, ornament, drape>.
Skirt / lower garment: <layer order, silhouette, asymmetric panels>.
Legs and shoes: <material, ribbons, cuff height, heels>.
Hair ornament and jewellery: <position and selected design>.
Remove <legacy clothing and accessories> from the identity images.
Do not blend two costume designs.

Pose: <gesture and balance; identify the reaching hand>.
Composition: <ratio>, full body with <headroom>, floor below feet,
and margins beyond <wing tips, hair and hand>.
Perspective: <camera height and lens look consistent with the pose>.
Background: <setting with photographic depth>.
Lighting: <key, fill, rim>, preserving <selected skin undertone>.
Materials: <real satin sheen, stitching, woven texture, chiffon
transmission, metal reflections and lace thickness as applicable>.
Effects: <optional foreground / midground / background distribution>.
Keep the face unobstructed and sharp enough to recognize.

AVOID (never visible text): anime face, cel shading, plastic skin,
painted fabric, <wrong costume elements>, cropped body parts,
imported logos, text and watermarks.
```

不要同时要求近镜头的手与脸极锐利，又要求极浅景深。要数清手指时用适度景深，手有自然细节、背景柔化，不以强虚化藏畸形。

## 5. 同一真人彻底换装

```text
Edit Image 1. Keep the SAME person's face, hair and body identity.
Replace the ENTIRE outfit with the costume from Image 2.
Image 2 is a costume blueprint only, not a face or style reference.
Preserve: <identity, expression, and any pose / background to retain>.
Replace with: <piece-by-piece garment specification>.
Remove completely: <superseded wings, neck ribbon, hip bows,
jewellery, skirt layers, shoes or other legacy items>.
Keep only these accessories: <explicit list>.
<New pose / background only if requested.>
Maintain photorealistic anatomy and real fabric behaviour.
```

“不留旧舞装”不能机械使用。舞装换校服时可删除翅膀；继续修极光之吻时保留翅膀。红格纹在某套校服正确，在纯粉白极光之吻错误。

## 6. 局部修正：变更白名单

```text
Edit Image 1 as the BASE PHOTO. Preserve <identity, pose, lighting,
wings and background> except for the changes below.
<Optional Image 2: face anchor only / costume blueprint only.>
Change only:
1. <specific defect and intended visible replacement>.
2. <another user-requested correction if needed>.
Keep everything else as close as possible to the base photo.
AVOID (never visible text): <short relevant failure list>.
```

按问题选用下面段落，不一次塞入全部：

### 手部

```text
Redraw only the reaching <character's right / left> hand: five distinct
fingers, one thumb and four fingers, natural joints and lengths,
relaxed welcoming gesture. Preserve arm direction and mild foreshortening.
<Palm faces camera / back of hand faces camera>.
Show nails only where anatomically visible; keep fingertips distinct.
```

先看底图决定掌面朝向，不能同时要求掌心对镜头与完整手背。不要求每根手指都有“拇指甲”。

### 胸口遮盖

```text
Raise the opaque <fabric> neckline to the collarbone, fully filling
the upper-chest area with matching fabric and <requested lace trim>.
No keyhole or transparent opening. Use a modest slim bodice silhouette,
preserving <specified heart brooch> in its intended position.
```

### 清理错误配色

```text
Replace every <wrong plaid / dark-red fabric> area with <correct plain
pink satin / white lace>. Recolour <specified bows and ribbon lacing>.
Preserve construction and <gold accents>, except for these explicit
colour and pattern corrections. Keep <eye colour> unchanged.
```

### 外扩构图

```text
Expand the canvas and reduce the subject's size within it, preserving
pose and body proportions. Add <headroom>, <floor space> and margins
beyond <wings and hand>. Extend the existing background naturally;
do not stretch the body or invent limbs.
```

### 从 CG 拉回摄影

```text
Preserve composition, person, pose and costume. Render as a real
photograph: natural skin microtexture, varied hair strands,
<specific fabric behaviour>, matched physical lighting, photographic
focus falloff and grounded contact shadows. Remove painted, waxy,
overly perfect rendered surfaces.
```

### 花瓣 / 蝴蝶等特效

```text
Add <specified effects> in a gentle swirl at multiple depths: a few
larger softly blurred foreground elements, clear midground details,
small distant glints. Match existing light and depth of field.
Keep face, hands and key costume details unobstructed. No flat stickers
or copied cover typography.
```

## 7. 项目版本记录

保存在项目中，不写回可分享技能包；按实际结果填写。

```text
版本 / 任务：定脸、全身参考、设定表、成片或修正
底图与参考：文件名 + 每图用途
身份状态：候选 / 用户已选定
允许修改 / 必须保留：
输出文件 / 提示词文件：
检查：脸、眼发、材质、手、服装、构图、特效、文字
需修正或无法确认：
下一轮从哪张图继续：
```
