# 电商复购与客户分群

[阅读报告与全部 5 张图表](https://54621213.github.io/ecommerce-sql/) · [作品集](https://54621213.github.io/portfolio/)

## 电商客户在首购后多久回来？

通过 Python 清洗交易明细，再用 SQL 分析 40,077 笔正向订单。5,878 位可识别客户中，72.4% 在样本期内下过两单或更多。为减少观察时间差异，以首次观察的购买日为基准，只保留能观察完整 90 天的客户，并排除当日拆单。**5,281 人中有 2,350 人在第 1 至 90 天再次购买，占 44.5%。** 两个数字的分母与时间口径不同，无法据此判断复购下降。

[90 天复购 SQL](repurchase_90d.sql) · [留存与贡献度 SQL](analysis.sql) · [清洗和绘图](analyze.py)

![首购月份留存热图](charts/02_cohort_retention.png)

数据来自 [Daqing Chen, Online Retail II, UCI](https://doi.org/10.24432/C5CG6D)，遵循 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。去重后仅统计正数量、正单价且未取消的有效销售明细。销售额包含匿名订单，客户分析排除匿名订单。建议在首购满 30 天仍未复购的客户中随机测试提醒，用后续 60 天复购率和退订率评估效果。

## 复现分析

使用 Python 3.10 或更新版本，在仓库根目录运行以下命令。

```sh
python -m pip install -r requirements.txt
python download_data.py
python analyze.py
```

原始数据写入 `data/raw/`，生成的表格、图表与 SQLite 数据库保存在 `outputs/`。在生成的 `outputs/retail_analysis.sqlite` 中执行 `repurchase_90d.sql` 计算 90 天复购率，执行 `analysis.sql` 查看订单、留存与分群指标。

网页展示 `charts/` 中的分析快照。更新报告时，请先核对结果再替换图表。绘图需安装中文字体，数据源修订可能影响复现结果。
