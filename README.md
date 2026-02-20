# 北京市二手房数据分析项目

## 项目简介

&emsp;&emsp;本项目针对北京市东城区、海淀区、通州区、怀柔区四个城区的二手房市场进行数据采集与分析。通过爬虫获取安居客网站的房源信息，经过预处理后进行多维度统计分析、可视化展示和机器学习建模预测。

## 环境要求

- Python 3.8+
- 依赖库：见下方安装命令

```bash
pip install requests beautifulsoup4 lxml pandas numpy matplotlib seaborn folium scikit-learn fake_useragent
```

## 文件结构

```
project/
├── main.py              # 主程序入口
├── crawler.py           # 数据爬取模块
├── preprocessing.py     # 数据预处理模块
├── analysis.py          # 统计分析与可视化模块
├── factor_analysis.py   # 影响因素分析模块
├── heatmap.py           # 热力图绑定模块
├── prediction.py        # 房价预测模块
├── README.md            # 本说明文档
├── beijing_housing_raw_data.csv      # 原始数据（爬虫输出）
└── beijing_housing_clean_data.csv    # 清洗后数据（预处理输出）
```

## 快速开始

### 一键运行全部功能

```bash
python main.py
```

&emsp;&emsp;该命令将依次执行：数据爬取 → 数据预处理 → 统计分析 → 因素分析 → 热力图生成 → 房价预测

### 分步执行各功能

#### 1. 数据爬取

```python
from crawler import run_crawler

# 爬取数据，每个城区目标3000条
df = run_crawler(output_file='beijing_housing_raw_data.csv', target_per_district=3000)
```

输出文件：`beijing_housing_raw_data.csv`

#### 2. 数据预处理

```python
from preprocessing import clean_housing_data
import pandas as pd

# 读取原始数据
df = pd.read_csv('beijing_housing_raw_data.csv')

# 执行数据清洗
df_clean = clean_housing_data(df, output_file='beijing_housing_clean_data.csv')
```

输出文件：`beijing_housing_clean_data.csv`

预处理操作包括：
- `remove_duplicates()`: 去除重复值
- `handle_missing_values()`: 处理缺失值
- `convert_data_types()`: 数据类型转换
- `detect_and_handle_outliers()`: 异常值检测与处理

#### 3. 统计分析与可视化

```python
from analysis import run_all_analysis
import pandas as pd

df = pd.read_csv('beijing_housing_clean_data.csv')
run_all_analysis(df)
```

输出图片：
- `analysis_total_price.png` - 总价分析（图1-4）
- `analysis_unit_price.png` - 单价分析（图5-8）
- `analysis_house_type.png` - 户型分析（图9-12）
- `analysis_floor.png` - 楼层分析（图13-16）
- `analysis_area.png` - 面积分析（图17-20）
- `analysis_building_year.png` - 建筑年代分析（图21-24）
- `analysis_elevator.png` - 电梯情况分析（图25-28）

&emsp;&emsp;单独调用某一分析：

```python
from analysis import analyze_total_price, analyze_unit_price, analyze_house_type
from analysis import analyze_floor, analyze_area, analyze_building_year, analyze_elevator

# 总价分析
analyze_total_price(df, save_path='analysis_total_price.png')

# 单价分析
analyze_unit_price(df, save_path='analysis_unit_price.png')

# 户型分析
analyze_house_type(df, save_path='analysis_house_type.png')

# 楼层分析
analyze_floor(df, save_path='analysis_floor.png')

# 面积分析
analyze_area(df, save_path='analysis_area.png')

# 建筑年代分析
analyze_building_year(df, save_path='analysis_building_year.png')

# 电梯情况分析
analyze_elevator(df, save_path='analysis_elevator.png')
```

#### 4. 影响房价因素分析

```python
from factor_analysis import run_factor_analysis
import pandas as pd

df = pd.read_csv('beijing_housing_clean_data.csv')
run_factor_analysis(df)
```

输出图片：
- `analysis_area_price_relationship.png` - 面积与价格关系（图29-32）
- `analysis_multiple_factors.png` - 多因素分析（图33-36）

单独调用：

```python
from factor_analysis import analyze_area_price_relationship, analyze_multiple_factors

# 面积价格关系分析
analyze_area_price_relationship(df, save_path='analysis_area_price_relationship.png')

# 多因素综合分析
analyze_multiple_factors(df, save_path='analysis_multiple_factors.png')
```

#### 5. 热力图分析

```python
from heatmap import run_heatmap_analysis
import pandas as pd

df = pd.read_csv('beijing_housing_clean_data.csv')
run_heatmap_analysis(df)
```

输出文件：
- `heatmap_unit_price.html` - 单价热力图（交互式）
- `heatmap_total_price.html` - 总价热力图（交互式）
- `heatmap_static.png` - 静态热力图

单独调用：

```python
from heatmap import create_unit_price_heatmap, create_total_price_heatmap, create_static_heatmap

# 生成单价热力图
create_unit_price_heatmap(df, save_path='heatmap_unit_price.html')

# 生成总价热力图
create_total_price_heatmap(df, save_path='heatmap_total_price.html')

# 生成静态热力图
create_static_heatmap(df, save_path='heatmap_static.png')
```

#### 6. 房价预测模型

```python
from prediction import build_prediction_model
import pandas as pd

df = pd.read_csv('beijing_housing_clean_data.csv')
build_prediction_model(df)
```

输出图片：
- `model_evaluation.png` - 模型评估结果（图37-40）

该模块训练两个模型：
- 线性回归模型
- 随机森林模型

并输出模型评估指标（R²、RMSE、MAE）和特征重要性排序。

## 数据字段说明

| 字段名 | 类型 | 说明 |
|:---|:---|:---|
| 链接 | string | 房源详情页URL |
| 标题 | string | 房源标题 |
| 户型 | string | 如"2室1厅" |
| 建筑面积 | string | 如"89.5㎡" |
| 朝向 | string | 如"南北" |
| 区域 | string | 板块名称，如"崇文门" |
| 城区 | string | 东城区/海淀区/通州区/怀柔区 |
| 标签 | string | 房源标签，如"满五年,近地铁" |
| 总价(万) | string | 总价，如"498" |
| 单价(元/平) | string | 单价，如"73236元/㎡" |
| 小区名称 | string | 小区名 |
| 建筑年代 | string | 如"2006年" |
| 装修 | string | 精装修/简单装修/毛坯 |
| 建筑类型 | string | 普通住宅/公寓/别墅 |
| 楼层 | string | 如"低层(共6层)" |
| 电梯 | string | 有电梯/无电梯/未知 |

## 输出文件清单

| 文件名 | 说明 |
|:---|:---|
| beijing_housing_raw_data.csv | 爬虫采集的原始数据 |
| beijing_housing_clean_data.csv | 预处理后的清洁数据 |
| analysis_total_price.png | 总价分析可视化 |
| analysis_unit_price.png | 单价分析可视化 |
| analysis_house_type.png | 户型分析可视化 |
| analysis_floor.png | 楼层分析可视化 |
| analysis_area.png | 面积分析可视化 |
| analysis_building_year.png | 建筑年代分析可视化 |
| analysis_elevator.png | 电梯情况分析可视化 |
| analysis_area_price_relationship.png | 面积价格关系分析 |
| analysis_multiple_factors.png | 多因素分析 |
| heatmap_unit_price.html | 单价热力图（交互式） |
| heatmap_total_price.html | 总价热力图（交互式） |
| heatmap_static.png | 静态热力图 |
| model_evaluation.png | 预测模型评估 |

## 注意事项

1. **爬虫使用**：爬虫内置了反爬措施和断点续爬功能。如果中途中断，重新运行会自动从上次位置继续。

2. **字体问题**：可视化需要中文字体支持。如遇字体显示问题，请安装SimHei字体或修改`plt.rcParams['font.sans-serif']`配置。

3. **热力图查看**：HTML格式的热力图需要在浏览器中打开查看，支持缩放和拖拽交互。

4. **内存占用**：完整数据集约12000条记录，内存占用约50MB，普通配置即可运行。

## 作者信息

北京邮电大学 Python程序设计与R语言 期末作业

2025年1月
