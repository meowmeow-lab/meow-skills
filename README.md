# meow-skills

喵喵把日常创作、网站开发和个人工作流整理成可复用的 Agent Skills。

| Skill | 用途 |
| --- | --- |
| [meow-anime-to-real](skills/meow-anime-to-real) | 二次元人物转真人：定脸、角色设定表、服装还原、摄影成片与逐轮修正。 |
| [meow-cover](skills/meow-cover) | 用人物图、截图和标题生成品牌封面，支持小红书、抖音、视频号和 B 站。 |
| [meow-delegate](skills/meow-delegate) | 通过本机 Agent CLI 派发任务，保留回执并复核结果。 |
| [meow-xianyu-deal-hunter](skills/meow-xianyu-deal-hunter) | 检查闲鱼商品、卖家和交易凭证。 |

每个 Skill 在 `skills/<技能名>/` 下有自己的 `SKILL.md`。用 [Skills CLI](https://github.com/vercel-labs/skills) 选择要安装的 Skill。

```bash
npx skills add meowmeow-lab/meow-skills --list
npx skills add meowmeow-lab/meow-skills --skill meow-cover -a codex
```

Claude Code 可以使用 `-a claude-code`。手动安装时，将整个技能文件夹复制进项目的 `.agents/skills/`（Codex）或 `.claude/skills/`（Claude Code）。

## 二次元人物转真人

| 动漫服装参考 · 星宫莓 | AI 真人化 · 极光之吻 v2 |
| --- | --- |
| ![星宫莓极光之吻动漫服装参考](examples/anime-to-real/ichigo-aurora-anime.jpg) | ![星宫莓极光之吻AI真人化v2](examples/anime-to-real/ichigo-aurora-v2-generated.png) |

[查看动漫与生成图对照、角色设定表和迭代过程](examples/anime-to-real/README.md) · [图片来源说明](examples/anime-to-real/ASSETS.md)

做星宫莓的真人版时，我已经有了满意的脸和角色设定表，但扩成全身后，旧衣服里的红格纹、大红结还是混进了极光之吻。下一轮除了修手指，还得逐件清掉混装，再给裙子结构和花瓣特效分别找参考。

我把这段过程，以及紫翠兰、美月的定脸和设定表尝试，整理成了 [meow-anime-to-real](skills/meow-anime-to-real)。它会先确定每张参考图管什么：真人图管身份，动漫卡管衣服，封面管氛围；再从现有素材继续做到成片。

```text
角色描述 → 真人定脸 → 全身参考 → 多视图设定表 → 摄影成片 → 局部修正
```

已有满意的脸或全身图，可以直接从后续阶段开始。上传参考后可以这样用：

```text
使用 $meow-anime-to-real。
图一是已经选定的真人脸，只借五官、头发和肤色；
图二是动漫服装卡，只借服装结构，不借动漫脸；
图三只借场景和花瓣氛围，不带入文字或 logo。
请做完整全身摄影图，并检查手指、衣服层次和头脚留白。
```

需要能生成和编辑图片的 Agent 环境。技能提供工作方法和提示词，不自带生成模型，也不保证每轮都能锁住同一张脸。[完整介绍与安装](skills/meow-anime-to-real/README.md) · [提示词模板](skills/meow-anime-to-real/references/prompts.md) · [项目复盘](skills/meow-anime-to-real/references/project-lessons.md)

## 闲鱼淘货

刷闲鱼时，同一个「前男友送的」能出现在好几个商品里，点进去连图都一样。我把自己接下来会查的东西写成了一个 Skill。发一条商品链接给 Agent，它会帮你看卖家像不像在出个人闲置、商品有哪些凭证、下单前还要问什么。

### 筛选结果长什么样

这是离线脚本用虚构商品跑出的一条结果。商品标的是 9 成新，有购买记录，缺平台验货标记，所以被筛掉了。

```text
[DROP] ¥280 小CK 链条包 9成新 专柜购买记录
       condition=95 evidence=T3 red_flags=0
       block: gate:used_needs_inspection
```

脚本只处理已经收集到的商品卡。过了这轮，Agent 还会看卖家主页和商品详情。[完整的离线输出](examples/expected-output.txt)

### 它会看什么

- **卖家主页**。看在售商品里有没有重复的型号、账号用了多久、卖出了多少件，也看买家后来补了什么评价。[卖家筛查规则](skills/meow-xianyu-deal-hunter/references/seller-vetting.md)
- **商品凭证**。美妆会看页面有没有验货宝标记、能不能提供原购买记录。衣服会看领口、袖口和洗标实拍。二手手机会查来源、拆修换件记录和验机结果。[成色和凭证](skills/meow-xianyu-deal-hunter/references/conditions.md) · [服装和电子产品](skills/meow-xianyu-deal-hunter/references/category-checks.md)
- **交易和收货**。遇到私下转账要求就跳过，并提醒你把商品细节留在闲鱼聊天里。收货时从没拆封的包裹开始录像，验完再确认。[交易和收货](skills/meow-xianyu-deal-hunter/references/transaction.md)

### 安装和使用

以 Claude Code 为例，把整个 [Skill 目录](skills/meow-xianyu-deal-hunter) 放进技能目录。

```bash
git clone https://github.com/meowmeow-lab/meow-skills.git
cd meow-skills
mkdir -p ~/.claude/skills
cp -r skills/meow-xianyu-deal-hunter ~/.claude/skills/
```

重开会话后，可以直接发商品链接，再加一句「我想找个人闲置，先帮我看卖家主页，有哪项没核实也告诉我」。在网页上搜索和查看商品时，Agent 需要能操作你已登录的浏览器。长期关注的品牌和预算可以填进本地的 `config.json`，格式见 [配置样例](skills/meow-xianyu-deal-hunter/config.example.json)。

想先试离线脚本的话，在仓库根目录运行下面这条命令。用 Python 3 即可。

```bash
python -X utf8 skills/meow-xianyu-deal-hunter/scripts/dealfilter.py examples/listings.json
```

[MIT License](LICENSE) · [meow-cover 品牌插画说明](skills/meow-cover/ASSETS.md)
