# 闲鱼筛选器：离线测试

用于修改 `meow-xianyu-deal-hunter` 筛选规则后的回归检查。商品、卖家和编号均为虚构，不代表真实交易或推荐。

在仓库根目录执行：

```bash
python -X utf8 skills/meow-xianyu-deal-hunter/scripts/dealfilter.py examples/listings.json
```

将输出与 [expected-output.txt](../examples/expected-output.txt) 对照。规则变化时，同步更新测试数据与预期输出。

| 用例 | 检查内容 |
| --- | --- |
| 1 | 试色商品、一手凭证与合理价格 |
| 2 | 全新商品、赠礼说法和库存图 |
| 3 | 使用成色与平台验货标记 |
| 4 | 多项风险提示与缺少验货凭证 |
| 5 | 品牌错字与缺少凭证 |
| 6 | 单色眼影的来源与有效期 |
| 7 | 租赁关键词 |
| 8 | 使用过的商品仅有购买记录 |
| 9 | 成色较差、只在描述中声称验货 |

数据文件：[listings.json](../examples/listings.json)。相关规则：[成色与凭证](../skills/meow-xianyu-deal-hunter/references/conditions.md)、[价格判断](../skills/meow-xianyu-deal-hunter/references/pricing.md)。

[返回示例目录](../examples/README.md)
