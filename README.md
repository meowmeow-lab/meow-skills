# meow-skills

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
python skills/meow-xianyu-deal-hunter/scripts/dealfilter.py examples/listings.json
```

[MIT License](LICENSE)
