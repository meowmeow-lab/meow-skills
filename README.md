# meow-skills

## 闲鱼淘货 · meow-xianyu-deal-hunter

给 Agent 用的闲鱼筛选技能。它根据卖家主页、商品实拍、购买凭证和验货信息筛选候选，并说明哪项证据还要核对。

- 找个人闲置时，结合主页里的商品类型、重复型号、成交节奏和追加评价来判断。
- 按品类检查成色和证据。美妆看验货标记与购买凭证，衣服看易磨损的位置和洗标，手机看购买记录、拆修和验机结果。
- 交易走闲鱼平台。技能会列出付款前要确认的事项，以及收货时该怎么验。

### 安装

将 `skills/meow-xianyu-deal-hunter` 整个目录复制到你的 Agent 的技能目录。例如 Claude Code 可以这样安装。

```bash
mkdir -p ~/.claude/skills
cp -r skills/meow-xianyu-deal-hunter ~/.claude/skills/
```

安装后可以直接问「帮我判断这条闲鱼商品值不值得买」或「按预算找几件个人闲置，再告诉我下单之前要核实什么」。

在技能目录中，可以将 `config.example.json` 复制为 `config.json` 保存自己的预算和偏好。使用网页搜索时，Agent 需要能操作你已登录的浏览器。是否下单由你决定。

### 离线试跑

```bash
python skills/meow-xianyu-deal-hunter/scripts/dealfilter.py examples/listings.json
```

样例里的 9 件商品都是虚构数据。脚本只做卡片初筛，`PASS` 代表进入下一轮核查。完整判断还需要查看卖家主页和商品证据。

### English

An agent skill for screening second-hand listings on Xianyu. It evaluates seller profiles and listing evidence, with dedicated checks for cosmetics, clothing and electronics. Copy the whole skill directory into your agent's skills directory. The Python helper runs offline on the synthetic fixtures included here.

MIT License
