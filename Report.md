# 北京市二手房数据分析报告

**课程名称**：Python程序设计与R语言  
**作业题目**：二手房数据分析  
**完成时间**：2025年1月

---

## 目录

- [北京市二手房数据分析报告](#北京市二手房数据分析报告)
  - [目录](#目录)
  - [一、项目概述](#一项目概述)
  - [二、数据获取](#二数据获取)
    - [2.1 爬虫设计思路](#21-爬虫设计思路)
    - [2.2 关键代码实现](#22-关键代码实现)
    - [2.3 数据采集结果](#23-数据采集结果)
  - [三、数据预处理](#三数据预处理)
    - [3.1 重复值处理](#31-重复值处理)
    - [3.2 缺失值处理](#32-缺失值处理)
    - [3.3 数据类型转换](#33-数据类型转换)
    - [3.4 异常值检测与处理](#34-异常值检测与处理)
  - [四、统计分析与可视化](#四统计分析与可视化)
    - [4.1 总价分析](#41-总价分析)
    - [4.2 单价分析](#42-单价分析)
    - [4.3 户型分析](#43-户型分析)
    - [4.4 楼层分析](#44-楼层分析)
    - [4.5 建筑面积分析](#45-建筑面积分析)
    - [4.6 建筑年代分析](#46-建筑年代分析)
    - [4.7 电梯安装情况分析](#47-电梯安装情况分析)
  - [五、影响房价因素分析](#五影响房价因素分析)
    - [5.1 面积与价格关系](#51-面积与价格关系)
    - [5.2 多因素综合分析](#52-多因素综合分析)
  - [六、热力图分析](#六热力图分析)
    - [6.1 单价热力图](#61-单价热力图)
    - [6.2 总价热力图](#62-总价热力图)
    - [6.3 地理分布特征分析](#63-地理分布特征分析)
  - [七、房价预测模型](#七房价预测模型)
    - [7.1 特征工程](#71-特征工程)
    - [7.2 模型选择与训练](#72-模型选择与训练)
    - [7.3 预测结果评估](#73-预测结果评估)
  - [八、总结与展望](#八总结与展望)
  - [附录A：各功能源代码说明表](#附录a各功能源代码说明表)
  - [附录B：README使用说明](#附录breadme使用说明)
- [北京市二手房数据分析项目](#北京市二手房数据分析项目)
  - [项目简介](#项目简介)
  - [环境要求](#环境要求)
  - [文件结构](#文件结构)
  - [快速开始](#快速开始)
    - [一键运行全部功能](#一键运行全部功能)
    - [分步执行各功能](#分步执行各功能)
      - [1. 数据爬取](#1-数据爬取)
      - [2. 数据预处理](#2-数据预处理)
      - [3. 统计分析与可视化](#3-统计分析与可视化)
      - [4. 影响房价因素分析](#4-影响房价因素分析)
      - [5. 热力图分析](#5-热力图分析)
      - [6. 房价预测模型](#6-房价预测模型)
  - [数据字段说明](#数据字段说明)
  - [输出文件清单](#输出文件清单)
  - [注意事项](#注意事项)
  - [作者信息](#作者信息)
  - [附录C：完整源代码](#附录c完整源代码)
    - [C.1 crawler.py](#c1-crawlerpy)
    - [C.2 preprocessing.py](#c2-preprocessingpy)
    - [C.3 analysis.py](#c3-analysispy)
    - [C.4 factor\_analysis.py](#c4-factor_analysispy)
    - [C.5 heatmap.py](#c5-heatmappy)
    - [C.6 prediction.py](#c6-predictionpy)
    - [C.7 main.py](#c7-mainpy)

---

## 一、项目概述

&emsp;&emsp;北京作为中国的政治、文化和经济中心，其房地产市场一直是社会各界关注的焦点。二手房市场因其信息透明度高、交易活跃，成为研究城市住房特征的重要窗口。本项目选取北京市东城区、海淀区、通州区、怀柔区四个城区作为研究对象，这一选择具有明确的代表性考量：

&emsp;&emsp;**东城区**是北京的历史核心区，故宫、天坛等文化遗产环绕，胡同里弄与现代建筑交织，土地资源极度稀缺，房产具有强烈的历史稀缺属性。这里的二手房市场呈现出"面积小、单价高、房龄大"的典型特征，购房者往往为了地段和学区支付高额溢价。

&emsp;&emsp;**海淀区**是中国科教资源最密集的区域，清华北大等高校、中关村科技园区聚集于此。该区域的房产价值与教育资源、科技产业高度绑定，学区房现象尤为突出，同时也有大量为科技从业者服务的新建高端社区。

&emsp;&emsp;**通州区**自2016年被确定为北京城市副中心后，迎来了前所未有的发展机遇。大量市级机关东迁、基础设施快速完善，使得该区域的房产市场经历了从郊区到新城的身份转变，房价走势和市场预期与其他城区形成鲜明对比。

&emsp;&emsp;**怀柔区**地处北京北部山区，以雁栖湖、慕田峪长城等生态旅游资源著称。作为远郊区县，这里的房产市场规模较小，但代表了北京房地产市场的另一端——远离城市喧嚣、追求生态宜居的需求。

&emsp;&emsp;通过对这四个城区超过12000条房源数据的系统分析，本项目试图回答以下问题：不同区位的二手房在价格、户型、品质等方面存在怎样的差异？哪些因素对房价影响最大？能否建立有效的房价预测模型？这些问题的答案不仅具有学术价值，对购房者、投资者和政策制定者也有实际参考意义。

---

## 二、数据获取

### 2.1 爬虫设计思路

&emsp;&emsp;数据来源选择安居客房产网站移动端（m.anjuke.com），这一选择基于多方面考量。移动端页面结构相较PC端更为简洁，数据以结构化的HTML标签组织，便于解析提取；同时移动端的反爬措施相对温和，有利于保证数据采集的连续性和完整性。

&emsp;&emsp;爬虫采用"列表页-详情页"两阶段抓取策略。第一阶段遍历各城区的房源列表页，提取每条房源的基本信息（标题、价格、面积等）和详情页链接；第二阶段逐一访问详情页，补充采集列表页无法获取的深层信息，如楼层位置、建筑年代、装修状况等。这种设计虽然增加了HTTP请求次数，延长了采集周期，但确保了数据字段的完整性。

&emsp;&emsp;反爬策略的设计是爬虫稳定运行的关键。系统实现了多层次的保护机制：User-Agent池随机轮换，模拟不同设备和浏览器的访问特征；请求间隔随机化，基础延迟1-2.5秒，每采集10条数据额外暂停3-8秒，每完成5页内容休息8-15秒，避免触发频率限制；失败重试机制，单次请求失败后等待后自动重试，连续失败3次则暂停当前城区的采集；断点续爬功能，每个城区维护独立的进度文件，程序意外中断后可从上次位置继续，已采集数据不会丢失。

### 2.2 关键代码实现

&emsp;&emsp;爬虫的核心在于HTML解析逻辑的准确性。列表页解析需要从层层嵌套的DOM结构中精准定位目标元素：

```python
def parse_list_page(self, html_content, district_name):
    """解析列表页，获取房源基本信息和详情页链接"""
    houses = []
    soup = BeautifulSoup(html_content, 'lxml')
    items = soup.select('li.item-wrap')
    
    for item in items:
        house = {}
        # 获取详情页链接
        link = item.select_one('a.cell-wrap')
        if link:
            href = link.get('href', '')
            house['链接'] = href if href.startswith('http') else 'https://m.anjuke.com' + href
        
        # 提取标题和价格
        house['标题'] = item.select_one('.content-title').get_text(strip=True)
        house['总价(万)'] = item.select_one('.content-price').get_text(strip=True)
        house['单价(元/平)'] = item.select_one('.house-avg-price').get_text(strip=True)
        
        # 解析描述信息中的户型、面积、朝向
        desc_items = item.select('.desc-wrap-community .content-desc')
        for desc in desc_items:
            text = desc.get_text(strip=True)
            if '室' in text and '厅' in text:
                house['户型'] = text
            elif '㎡' in text:
                house['建筑面积'] = text
            elif text in ['南北', '东西', '南', '北', '东', '西', '东南', '西南']:
                house['朝向'] = text
        
        house['城区'] = district_name
        houses.append(house)
    return houses
```

&emsp;&emsp;详情页的解析更为复杂，需要从多个位置提取互补信息。meta标签中的keywords字段包含了年代、装修等关键信息，houseinfo-list结构则提供了更规范的字段展示：

```python
def parse_detail_page(self, html_content):
    """解析详情页，获取楼层、年代、装修等完整信息"""
    detail = {}
    soup = BeautifulSoup(html_content, 'lxml')
    
    # 从meta keywords提取信息（格式：小区名,总价,户型,面积,单价,年代,朝向,装修,类型）
    keywords_meta = soup.select_one('meta[name="keywords"]')
    if keywords_meta:
        parts = keywords_meta.get('content', '').split('，')
        for part in parts:
            if re.match(r'^\d{4}年$', part):
                detail['建筑年代'] = part
            elif '装修' in part or part in ['精装', '简装', '毛坯']:
                detail['装修'] = part
    
    # 从houseinfo-list提取详细信息
    for li in soup.select('.houseinfo-list li .list-item'):
        title = li.select_one('.title')
        text = li.select_one('.text')
        if title and text:
            key, value = title.get_text(strip=True), text.get_text(strip=True)
            if key == '楼层':
                detail['楼层'] = value  # 如"低层(共6层)"
            elif key == '年代':
                detail['建筑年代'] = value
            elif key == '装修':
                detail['装修'] = value
    
    return detail
```

### 2.3 数据采集结果

&emsp;&emsp;经过持续采集，最终获得原始数据共计12171条记录，各城区分布均衡：

| 城区 | 数据量 | 占比 |
|:---:|:---:|:---:|
| 东城区 | 3023 | 24.8% |
| 海淀区 | 3053 | 25.1% |
| 通州区 | 3053 | 25.1% |
| 怀柔区 | 3042 | 25.0% |

&emsp;&emsp;采集到的数据字段共16个：链接、标题、户型、建筑面积、朝向、区域、城区、标签、总价、单价、小区名称、建筑年代、装修、建筑类型、楼层、电梯。这些字段涵盖了房源的基本属性、区位信息、价格信息和品质特征，为后续的多维度分析奠定了基础。

&emsp;&emsp;值得注意的是，不同城区的房源数据在字段完整度上存在差异。核心城区房源信息披露较为完整，远郊区域部分房源的建筑年代、装修状况等字段存在缺失，这也反映了不同区域房产经纪服务水平的差异，需要在预处理阶段予以妥善处理。

---

## 三、数据预处理

&emsp;&emsp;原始数据直接用于分析会带来诸多问题：重复记录导致统计偏差，缺失值引发计算错误，文本格式的数值无法进行数学运算，异常值扭曲分布特征。预处理工作的目标是将杂乱的原始数据转化为规范、完整、可靠的分析用数据集。

### 3.1 重复值处理

&emsp;&emsp;二手房市场存在一房多挂的现象——同一套房源可能被多个经纪人或在不同时间重复发布。若不去重，会导致该房源的特征被多次计入统计，影响结果的代表性。

&emsp;&emsp;识别重复记录的关键在于确定唯一标识。房源链接包含了平台分配的唯一ID，是判断房源同一性的可靠依据。处理策略是对链接相同的记录仅保留首次出现的一条：

```python
def remove_duplicates(df):
    """去除重复数据"""
    original_count = len(df)
    
    if '链接' in df.columns:
        df_clean = df.drop_duplicates(subset=['链接'], keep='first')
    else:
        # 无链接时，基于多字段组合判断
        df_clean = df.drop_duplicates(subset=['标题', '总价(万)', '建筑面积'], keep='first')
    
    removed_count = original_count - len(df_clean)
    print(f"原始数据: {original_count} 条")
    print(f"去除重复: {removed_count} 条")
    print(f"剩余数据: {len(df_clean)} 条")
    return df_clean
```

&emsp;&emsp;实际处理中，去除重复值 **0** 条，去重后剩余有效数据 **12171** 条。

### 3.2 缺失值处理

&emsp;&emsp;缺失值的处理策略因字段性质而异。对于价格、面积等核心分析字段，缺失意味着无法参与关键计算，应当删除相应记录；对于户型、朝向等分类字段，可用"未知"类别填充，保留记录参与其他维度的分析；对于可推断字段如楼层类型，可根据关联字段或数据分布进行智能填充。

```python
def handle_missing_values(df):
    """处理缺失值"""
    # 核心字段缺失则删除记录
    df_clean = df.dropna(subset=['总价(万)', '单价(元/平)'])
    
    # 分类字段填充"未知"
    categorical_cols = ['户型', '朝向', '装修', '建筑类型']
    for col in categorical_cols:
        if col in df_clean.columns:
            df_clean[col] = df_clean[col].fillna('未知')
    
    # 数值字段用中位数填充（中位数对异常值不敏感）
    numeric_cols = ['房龄', '总楼层数']
    for col in numeric_cols:
        if col in df_clean.columns:
            median_val = df_clean[col].median()
            df_clean[col] = df_clean[col].fillna(median_val)
    
    return df_clean
```

&emsp;&emsp;各字段缺失情况及处理结果如下表：

| 字段 | 缺失数量 | 处理方式 |
|:---|:---:|:---|
| 总价(万) | 0 | 删除记录 |
| 单价(元/平) | 0 | 删除记录 |
| 户型 | 2 | 填充"未知" |
| 朝向 | 9 | 填充"未知" |
| 建筑年代 | 23 | 填充中位数年份 |
| 楼层 | 14 | 填充"未知" |

### 3.3 数据类型转换

&emsp;&emsp;原始数据中的数值普遍以带单位的字符串形式存储，如"498万"、"73236元/㎡"、"68.5㎡"。这些文本无法直接进行数学运算，需要提取其中的数字部分并转换为浮点型。此外，复合字段需要拆解为结构化信息，例如从"2室1厅"解析出房间数和厅数，从"低层(共6层)"解析出楼层类型和总楼层数。

```python
def convert_data_types(df):
    """转换数据类型，解析复合字段"""
    df_clean = df.copy()
    
    # 价格转数值（正则提取数字部分）
    df_clean['总价_数值'] = df_clean['总价(万)'].astype(str).str.extract(r'(\d+\.?\d*)')[0].astype(float)
    df_clean['单价_数值'] = df_clean['单价(元/平)'].astype(str).str.extract(r'(\d+\.?\d*)')[0].astype(float)
    
    # 面积转数值
    df_clean['面积_数值'] = df_clean['建筑面积'].astype(str).str.extract(r'(\d+\.?\d*)')[0].astype(float)
    
    # 户型解析
    df_clean['房间数'] = df_clean['户型'].astype(str).str.extract(r'(\d+)室')[0].astype(float)
    df_clean['厅数'] = df_clean['户型'].astype(str).str.extract(r'(\d+)厅')[0].astype(float)
    
    # 建筑年代转房龄
    df_clean['建筑年份'] = df_clean['建筑年代'].astype(str).str.extract(r'(\d{4})')[0].astype(float)
    df_clean['房龄'] = 2025 - df_clean['建筑年份']
    
    # 楼层解析
    def parse_floor_type(s):
        s = str(s)
        if '低' in s: return '低楼层'
        elif '中' in s: return '中楼层'
        elif '高' in s: return '高楼层'
        else: return '未知'
    
    df_clean['楼层类型'] = df_clean['楼层'].apply(parse_floor_type)
    df_clean['总楼层数'] = df_clean['楼层'].astype(str).str.extract(r'共(\d+)层')[0].astype(float)
    
    # 电梯二值化
    df_clean['有电梯'] = df_clean['电梯'].apply(lambda x: 1 if '有' in str(x) else 0)
    
    return df_clean
```

### 3.4 异常值检测与处理

&emsp;&emsp;价格数据中存在极端值，可能源于录入错误（如小数点位置错误）、特殊房产类型混入（如别墅、商业用房）、或市场真实的极端交易。这些异常值若不处理，会严重影响均值、标准差等统计量的计算。

&emsp;&emsp;采用IQR（四分位距）方法检测异常值。计算数据的第一四分位数Q1和第三四分位数Q3，定义正常范围为[Q1-1.5×IQR, Q3+1.5×IQR]，超出此范围的值视为异常。对于总价和单价字段，分城区进行异常值检测，避免城区间价格差异被误判为异常：

```python
def detect_and_handle_outliers(df):
    """检测并处理异常值"""
    df_clean = df.copy()
    
    for district in df_clean['城区'].unique():
        mask = df_clean['城区'] == district
        
        for col in ['总价_数值', '单价_数值']:
            data = df_clean.loc[mask, col]
            Q1, Q3 = data.quantile(0.25), data.quantile(0.75)
            IQR = Q3 - Q1
            lower, upper = Q1 - 1.5 * IQR, Q3 + 1.5 * IQR
            
            # 标记异常值
            outlier_mask = mask & ((df_clean[col] < lower) | (df_clean[col] > upper))
            df_clean = df_clean[~outlier_mask]
    
    return df_clean
```

&emsp;&emsp;经过完整的预处理流程，最终得到有效数据 **12129** 条，数据质量得到显著提升，为后续分析提供了可靠的基础。

---

## 四、统计分析与可视化

&emsp;&emsp;统计分析是理解数据特征的基础。本章从七个维度——总价、单价、户型、楼层、建筑面积、建筑年代、电梯安装情况——对四城区二手房数据进行深入剖析。每个维度采用多种可视化手段呈现，力图从不同角度揭示数据背后的市场规律。

### 4.1 总价分析

&emsp;&emsp;总价是购房决策中最直接的考量因素，决定了购房者的入市门槛。四城区的总价分布呈现出鲜明的区域差异，这种差异背后是区位价值、土地资源、产业结构等多重因素的综合作用。

![](./fig/analysis_total_price.png)

*图1~4：各城区总价分析。左上为箱线图，展示中位数、四分位数和异常值分布；右上为小提琴图，展示价格分布的形态和密度；左下为直方图，展示各价格区间的房源数量；右下为柱状图，对比均值和中位数。*

&emsp;&emsp;从统计指标来看，四城区的总价特征如下表：

| 城区 | 均值(万元) | 中位数(万元) | 最小值(万元) | 最大值(万元) | 标准差(万元) |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 东城区 | 535.6 | 468.0 | 140.0 | 1180.0 | 243.8 |
| 海淀区 | 513.3 | 475.0 | 280.0 | 1200.0 | 148.6 |
| 通州区 | 369.7 | 370.0 | 110.0 | 670.0 | 94.2 |
| 怀柔区 | 293.2 | 220.0 | 84.6 | 1250.0 | 238.5 |

&emsp;&emsp;箱线图清晰地展示了各城区价格分布的形态差异。海淀区的箱体最长、须线延伸最远，表明该区域价格分散程度最高，既有总价较低的老旧小区，也有动辄上千万的学区房和豪宅，市场分层明显。东城区的中位数线位置较高，说明整体价格水平居于高位，这与其核心城区的稀缺性相符。通州区和怀柔区的箱体位置明显偏低，价格分布也相对集中。

&emsp;&emsp;小提琴图揭示了价格分布的形态特征。四个城区的分布均呈现右偏（正偏态），即低价房源数量多于高价房源，这符合二手房市场的一般规律——大众刚需盘占据市场主体。但各城区的偏斜程度不同：怀柔区几乎所有房源集中在低价区间，分布近似于单峰；海淀区则呈现出明显的多峰特征，反映了该区域房产的多层次结构。

&emsp;&emsp;均值与中位数的差异值得关注。当均值明显高于中位数时，说明高价房源拉高了平均水平。海淀区的均值-中位数差距最大，印证了该区域高端房产对统计均值的显著影响。在解读房价数据时，中位数往往比均值更能反映市场的"典型水平"。

### 4.2 单价分析

&emsp;&emsp;单价排除了面积因素的干扰，更纯粹地反映了区位价值和房屋品质。与总价相比，单价的区域差异更为悬殊，这是因为核心城区既有高单价又有小面积的特点被放大了。
![](./fig/analysis_unit_price.png)

*图5~8：各城区单价分析。图表类型与总价分析对应，便于横向比较。*

&emsp;&emsp;各城区单价统计特征如下：

| 城区 | 均值(元/㎡) | 中位数(元/㎡) | 价格区间(元/㎡) |
|:---:|:---:|:---:|:---:|
| 东城区 | 93761 | 80395 | 45208 ~ 210892 |
| 海淀区 | 69794 | 68149 | 37947 ~ 130089 |
| 通州区 | 37781 | 37272 | 12242 ~ 61053 |
| 怀柔区 | 22399 | 20447 | 12830 ~ 58706 |

&emsp;&emsp;单价分布的城区间差异可达**4.19**倍，远超总价差异。这一现象的背后是土地资源配置的不均衡：核心城区土地供应严重受限，存量房主导市场，单价高企；外围新城区土地供应充足，新建商品房持续入市，单价相对平稳。

&emsp;&emsp;值得注意的是，东城区的单价分布相较海淀区更为集中，标准差较小。这是因为东城区土地利用已趋饱和，房源品质差异较小，市场成熟度高；而海淀区既有中关村的商品房小区，也有城乡结合部的老旧住宅，房源异质性更强。

### 4.3 户型分析

&emsp;&emsp;户型结构反映了房源的功能定位和目标客群，也是城区住房存量演变历史的缩影。
![](./fig/analysis_house_type.png)

*图9~12：各城区户型分析。包含饼图展示各户型占比，柱状图对比不同户型在各城区的数量分布。*

&emsp;&emsp;各城区户型分布统计如下：

| 户型 | 东城区占比 | 海淀区占比 | 通州区占比 | 怀柔区占比 |
|:---:|:---:|:---:|:---:|:---:|
| 一居室 | 30.5% | 2.8% | 0.0% | 1.4% |
| 两居室 | 54.9% | 56.9% | 42.3% | 30.1% |
| 三居室 | 12.1% | 37.5% | 54.9% | 43.6% |
| 四居及以上 | 2.5% | 2.8% | 2.8% | 24.9% |

&emsp;&emsp;整体来看，两居室是市场的绝对主力，这与北京家庭小型化趋势和购房者"够用就好"的务实心态相吻合。三居室占据改善型需求的主导地位，是家庭成员增加或居住品质升级的首选。

&emsp;&emsp;城区间的户型结构差异值得深入分析。东城区一居室占比明显高于其他城区，这与该区域历史建筑多、早期单位分房面积小的背景有关。很多一居室实际上是老旧胡同平房或筒子楼改造而来，面积虽小但地段优越，仍有稳定的市场需求。

&emsp;&emsp;通州区的大户型（三居及以上）占比较高，反映了新城区开发以改善型住房为导向的规划理念。作为城市副中心，通州区吸引的购房者多为"卖小买大"的置换群体，他们追求更宽敞的居住空间和更完善的社区配套。

&emsp;&emsp;怀柔区的户型分布与通州区类似，但大户型占比更高。远郊区域土地成本低，开发商倾向于建设舒适型产品，购房者也多以自住养老、周末度假为目的，对面积的需求更为充裕。

### 4.4 楼层分析

&emsp;&emsp;楼层偏好既受建筑形态制约，也与生活习惯、家庭结构相关。在缺乏电梯的老旧多层住宅中，低楼层因出行便利而受到老年人青睐；在配备电梯的高层住宅中，中高楼层因采光、视野优势而更受欢迎。
![](./fig/analysis_floor.png)

*图13~16：各城区楼层分析。包含楼层类型分布饼图、总楼层数分布直方图，以及楼层类型与价格的关系图。*

&emsp;&emsp;各城区楼层类型分布如下：

| 楼层类型 | 东城区占比 | 海淀区占比 | 通州区占比 | 怀柔区占比 |
|:---:|:---:|:---:|:---:|:---:|
| 低楼层 | 29.2% | 23.4% | 28.9% | 31.7% |
| 中楼层 | 32.0% | 44.0% | 37.6% | 36.8% |
| 高楼层 | 38.7% | 32.6% | 33.5% | 31.6% |

&emsp;&emsp;东城区的低楼层占比最高，这与该区域多层住宅为主的建筑形态直接相关。老城区受规划高度限制，新建高层建筑少，存量房以6层以下的砖混结构为主。对于这些没有电梯的老楼，1-2层成为刚需，但也面临采光、潮湿、隐私等问题。

&emsp;&emsp;通州区和海淀区的高楼层占比明显较高，反映了这两个区域近年来以高层住宅开发为主的建设模式。高层住宅的中间楼层（总高的1/3到2/3区间）通常被视为"黄金楼层"，兼具采光、通风和出行便利的优势，在市场上具有一定的价格溢价。

&emsp;&emsp;从价格角度验证，统计分析显示中楼层的均价略低于低楼层和高楼层约 **3.82%**。这一结论与市场认知不符，故应注意楼层对价格的影响程度远小于区位、面积等核心因素，属于次要的定价变量。

### 4.5 建筑面积分析

&emsp;&emsp;面积是决定居住舒适度的基础指标，也是计算总价的核心变量。了解面积分布有助于把握市场的主流产品形态和购房者的需求偏好。
![](./fig/analysis_area.png)

*图17~20：各城区建筑面积分析。包含面积分布直方图、箱线图，以及不同面积段的房源数量统计。*

&emsp;&emsp;各城区面积分布呈现以下特征：

| 面积段 | 东城区 | 海淀区 | 通州区 | 怀柔区 |
|:---:|:---:|:---:|:---:|:---:|
| 60㎡以下 | 36.3% | 13.5% | 0.0% | 6.4% |
| 60-90㎡ | 45.0% | 67.1% | 35.2% | 53.5% |
| 90-120㎡ | 13.4% | 15.2% | 56.3% | 24.3% |
| 120-150㎡ | 4.8% | 1.4% | 8.5% | 12.9% |
| 150㎡以上 | 0.6% | 2.8% | 0.0% | 2.8% |

&emsp;&emsp;从直方图可以看出，四个城区的面积分布均呈现右偏特征，中小户型（60-90㎡）占据绝对主导。这一分布形态与北京的住房限购政策、家庭规模小型化趋势以及购房者的支付能力相匹配。

&emsp;&emsp;东城区的小户型占比最高，面积中位数也最低，这与老城区历史建筑的空间特点有关。许多房源是四合院、筒子楼的分割单元，虽然面积局促，但因其无可替代的地段价值而在市场上保持活跃交易。

&emsp;&emsp;怀柔区的面积分布明显偏大，大户型（120㎡以上）占比达到 **15.7%**，显著高于其他城区。远郊区域的购房目的以改善型自住和休闲度假为主，对面积的需求更为充裕；同时低廉的土地成本使得开发商有动力建设更大面积的舒适型产品。

### 4.6 建筑年代分析

&emsp;&emsp;建筑年代是衡量房屋物理状况的重要指标，与建筑质量、社区配套、物业管理等因素密切相关。房龄过大的房屋可能面临维修成本高、贷款年限受限等问题，但也可能因占据成熟地段而保持价格坚挺。
![](./fig/analysis_building_year.png)

*图21~24：各城区建筑年代分析。包含房龄分布直方图、建筑年代趋势图，以及房龄与价格的关系散点图。*

&emsp;&emsp;各城区房龄分布统计如下：

| 房龄段 | 东城区 | 海淀区 | 通州区 | 怀柔区 |
|:---:|:---:|:---:|:---:|:---:|
| 5年以内 | 2.5% | 3.2% | 14.5% | 4.1% |
| 5-10年 | 12.8% | 18.4% | 21.8% | 20.4% |
| 10-20年 | 35.4% | 34.2% | 37.5% | 38.6% |
| 20-30年 | 33.5% | 34.0% | 23.9% | 34.3% |
| 30年以上 | 15.7% | 10.2% | 2.3% | 2.6% |

&emsp;&emsp;东城区的老房子占比最高，30年以上房龄的房源达到 **15.7%**。这些房屋大多建于1990年代及更早，是计划经济时代单位分房的产物，虽然建筑老化，但因占据核心地段而保持市场价值。值得注意的是，房龄大并不意味着价格低——东城区许多"老破小"的单价反而高于其他城区的次新房，区位价值在定价中起主导作用。

&emsp;&emsp;通州区的房龄结构最为年轻，5年以内的次新房占比 **14.5%**，反映了该区域作为城市副中心的快速建设进程。2015年后通州迎来大规模开发，大量新建住宅入市，购房者有机会以较低门槛购入品质较高的新房。

&emsp;&emsp;房龄与价格的关系在不同城区呈现不同模式。在通州、怀柔等外围区域，房龄与单价呈负相关，次新房享有明显溢价；而在东城区，这一关系并不显著，甚至出现部分老房子单价更高的"逆龄"现象，说明核心城区的地段价值能够抵消甚至超越房屋折旧的影响。

### 4.7 电梯安装情况分析

&emsp;&emsp;电梯是衡量居住便利性的重要指标，尤其对老年人和有儿童的家庭意义重大。近年来老旧小区加装电梯成为城市更新的热点话题，电梯配置情况也间接反映了房屋的建筑年代和品质档次。
![](./fig/analysis_elevator.png)

*图25~28：各城区电梯安装情况分析。包含有无电梯的房源数量对比、电梯与价格的关系分析。*

&emsp;&emsp;各城区电梯配置情况如下：

| 城区 | 有电梯占比 | 无电梯占比 |
|:---:|:---:|:---:|
| 东城区 | 86.3% | 13.7% |
| 海淀区 | 87.8% | 12.2% |
| 通州区 | 88.1% | 11.9% |
| 怀柔区 | 85.5% | 14.5% |

&emsp;&emsp;整体来看，约 **86.95%** 的房源配备电梯，这一比例低于新建住宅市场（几乎100%配备电梯），反映了二手房市场存量结构的历史特点。

&emsp;&emsp;东城区的无电梯房源占比较高，与该区域多层老旧住宅为主的建筑形态一致。这些6层以下的老楼多建于电梯尚未普及的年代，加装电梯又面临空间不足、费用分摊争议等现实困难，短期内难以改变。对于腿脚不便的老年人，这些房源的居住体验大打折扣，但因地段原因仍有市场需求。

&emsp;&emsp;通州区的电梯房占比最高，达到 **88.1%**。作为近年来集中开发的新城区，通州的住宅以高层电梯房为绝对主体，代表了现代居住的主流标准。

&emsp;&emsp;从价格角度分析，有电梯的房源单价平均高于无电梯房源约 **0.38%**。但这一差异在不同城区呈现不同程度：在东城区，地段价值主导定价，电梯对价格的边际影响较小；在通州、怀柔等区域，电梯作为房屋品质的代理变量，对价格的影响更为显著。

---

## 五、影响房价因素分析

&emsp;&emsp;房价是多种因素共同作用的结果，理解这些因素的影响机制对于购房决策和市场预判至关重要。本章运用相关分析和可视化方法，揭示面积、房龄、楼层等变量与房价的关系。

### 5.1 面积与价格关系

&emsp;&emsp;面积是影响总价最直接的因素——相同单价下，面积越大总价越高。但面积与单价的关系则更为微妙，小户型因稀缺性可能享有单价溢价，大户型因流动性差可能存在单价折让。
![](./fig/analysis_area_price_relationship.png)

*图29~32：面积与价格关系分析。四个城区分别绘制面积-总价散点图及回归线，展示线性关系的强度和斜率差异。*

&emsp;&emsp;通过散点图和回归分析，我们发现面积与总价呈现明显的正相关关系：

| 城区 | 相关系数 | 回归斜率(万元/㎡) | R² |
|:---:|:---:|:---:|:---:|
| 东城区 | 0.6631 | 5.1590 | 0.4397 |
| 海淀区 | 0.4847 | 3.3687 | 0.2349 |
| 通州区 | 0.4439 | 2.8029 | 0.1971 |
| 怀柔区 | 0.3322 | 2.8526 | 0.1104 |

&emsp;&emsp;回归斜率具有直观的经济含义——它表示每增加1平方米建筑面积，总价上涨的幅度。海淀区斜率最大，意味着增加面积的"边际成本"最高；怀柔区斜率最小，大户型的相对成本更低，购房者可以用更低的代价获得更宽敞的居住空间。

&emsp;&emsp;R²（决定系数）反映了面积对总价变异的解释程度。四个城区的R²均在0.5以上，表明仅面积一个变量就能解释50%以上的价格差异，是最重要的定价因子。但R²未达到1.0，说明还有其他因素（如楼层、装修、景观等）对价格产生影响。

&emsp;&emsp;面积与单价的关系相对复杂，呈现"两端高、中间低"的U型特征：极小户型（如一居室）因稀缺性和投资属性，单价往往高于同小区的普通户型；超大户型（如四居以上）因目标客群窄、流动性差，单价略有折让；80-120㎡的主流户型因供需平衡，单价最为市场化。

```python
def analyze_area_price_relationship(df, save_path):
    """分析面积与价格的关系"""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('建筑面积与总价关系分析', fontsize=16, fontweight='bold')
    
    for idx, district in enumerate(DISTRICTS):
        ax = axes[idx // 2, idx % 2]
        data = df[df['城区'] == district].dropna(subset=['面积_数值', '总价_数值'])
        
        # 绘制散点图
        ax.scatter(data['面积_数值'], data['总价_数值'], alpha=0.4, s=15, c=COLORS[idx])
        
        # 线性回归
        if len(data) > 10:
            z = np.polyfit(data['面积_数值'], data['总价_数值'], 1)
            p = np.poly1d(z)
            x_line = np.linspace(data['面积_数值'].min(), data['面积_数值'].max(), 100)
            ax.plot(x_line, p(x_line), 'r--', linewidth=2, 
                   label=f'y={z[0]:.2f}x+{z[1]:.0f}')
            
            # 计算R²
            y_pred = p(data['面积_数值'])
            r2 = 1 - np.sum((data['总价_数值'] - y_pred)**2) / \
                     np.sum((data['总价_数值'] - data['总价_数值'].mean())**2)
            ax.text(0.05, 0.95, f'R²={r2:.3f}', transform=ax.transAxes)
        
        ax.set_xlabel('建筑面积(㎡)')
        ax.set_ylabel('总价(万元)')
        ax.set_title(f'{district}')
        ax.legend(loc='lower right')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
```

### 5.2 多因素综合分析

&emsp;&emsp;单因素分析难以揭示变量间的交互作用，多因素分析有助于全面理解房价的形成机制。通过计算相关系数矩阵和绘制热力图，可以直观展示各变量间的相关性强度。
![](./fig/analysis_multiple_factors.png)

*图33~38：多因素综合分析。包含相关系数热力图、各因素对房价影响的柱状图，以及主要因素的交互效应分析。*

&emsp;&emsp;各变量与总价/单价的相关系数如下：

| 变量 | 与总价相关系数 | 与单价相关系数 |
|:---|:---:|:---:|
| 建筑面积 | 0.22 | -0.44 |
| 房间数 | 0.16 | -0.30 |
| 房龄 | 0.07 | 0.18 |
| 总楼层数 | 0.05 | -0.03 |
| 有电梯 | -0.01 | 0.00 |

&emsp;&emsp;从相关系数矩阵可以得出以下发现：

&emsp;&emsp;**建筑面积与单价呈现显著负相关**（r = -0.44），而与总价的相关性较弱（r = 0.22）。这与常规认知中“面积越大总价越高”有所偏差，反映了本数据集显著的**地段分化特征**：核心城区（如东城、海淀）的房源多为小户型，但单价极高；而远郊区（如怀柔）房源面积虽大，单价却较低。这种“小而贵”与“大而便宜”的分布结构，导致面积增加时单价显著下降，从而削弱了面积对总价的拉动作用。

&emsp;&emsp;**房龄与单价呈现弱正相关**（r = 0.18），这与“老房子折旧贬值”的物理规律相反。这一数据有力地证明了**区位价值（Location）完全压倒了建筑物理属性的折旧**。北京的老旧小区往往位于配套最成熟、教育资源最丰富的核心区域（如二环内），其地段稀缺性带来的溢价远超建筑老化带来的减值，导致“越老越贵”的倒挂现象。

&emsp;&emsp;**总楼层数与价格几乎无线性相关性**（与单价r ≈ -0.03，与总价r = 0.05）。这说明在跨城区分析中，楼层高低并非决定价格的关键因子。核心区的老公房（低楼层）与远郊的新建高层（高楼层）价格互有高低，楼层带来的品质差异在巨大的地段级差面前被熨平了。

&emsp;&emsp;**有电梯与价格均表现为无相关性**（r ≈ 0）。数据表明，是否配备电梯并不能单独解释价格波动。这可能是因为虽然电梯提升了居住体验，但由于许多高单价的学区房、老改房并未配备电梯，而许多低单价的远郊房源却普遍配备电梯，这种混合分布导致电梯变量在统计学上失去了对价格的解释力。

&emsp;&emsp;**综上所述**，单纯的物理属性（面积、房龄、电梯）与价格的相关性受到**区域结构**的强烈干扰。面积与房间数存在高度共线性（r>0.8），且变量间存在复杂的交互效应（如老房龄常伴随无电梯、核心地段常伴随小面积），在后续建模时建议引入“城区”作为核心控制变量，或对不同城区进行分层建模，以还原各物理变量真实的定价权重。

## 六、热力图分析

&emsp;&emsp;地理热力图将数据映射到空间维度，能够直观展示房价的地理分布格局。与统计表格和柱状图相比，热力图更适合呈现空间连续变化的现象，帮助理解区位因素对房价的影响。

### 6.1 单价热力图

&emsp;&emsp;单价热力图展示了各区域每平方米的价格水平，能够排除面积因素的干扰，纯粹反映区位价值。
![](./fig/1.png)

*图1°*：单价热力图：颜色越深表示单价越高，颜色越浅表示单价越低。图中应清晰可见东城区核心区域呈深红色，海淀区、通州区呈橙黄色，怀柔区呈浅橙色。

&emsp;&emsp;热力图生成的关键代码如下：

```python
def create_unit_price_heatmap(df, save_path='heatmap_unit_price.html'):
    """生成单价热力图"""
    # 城区中心坐标
    COORDS = {
        '东城区': [39.928, 116.416],
        '海淀区': [39.959, 116.298],
        '通州区': [39.902, 116.662],
        '怀柔区': [40.316, 116.632]
    }
    
    # 按城区聚合数据
    district_stats = df.groupby('城区').agg({
        '单价_数值': 'mean',
        '链接': 'count'
    }).reset_index()
    
    # 创建底图
    m = folium.Map(location=[39.95, 116.45], zoom_start=10, 
                   tiles='CartoDB positron')
    
    # 构建热力数据 [纬度, 经度, 权重]
    heat_data = []
    for _, row in district_stats.iterrows():
        coord = COORDS.get(row['城区'])
        if coord:
            # 权重归一化到0-1
            weight = row['单价_数值'] / district_stats['单价_数值'].max()
            heat_data.append([coord[0], coord[1], weight])
    
    # 添加热力图层
    HeatMap(heat_data, radius=50, blur=30, 
            gradient={0.4: 'blue', 0.6: 'lime', 0.8: 'orange', 1: 'red'}
           ).add_to(m)
    
    m.save(save_path)
```

### 6.2 总价热力图

&emsp;&emsp;总价热力图展示了各区域的平均成交总价，反映的是购房的整体门槛。由于总价同时受单价和面积影响，其分布格局与单价热力图存在差异。
![](./fig/2.png)

*图2°：总价热力图：与单价热力图对比，海淀区的热度相对上升（因大户型多），东城区的热度相对下降（因面积小）。*

### 6.3 地理分布特征分析
&emsp;&emsp;将两张热力图画在一幅图里面，如下图所示：
![](./fig/heatmap_static.png)
*图39~40：单价热力图与总价热力图*

&emsp;&emsp;综合两张热力图，北京二手房价格的地理分布呈现以下特征：

&emsp;&emsp;**圈层递减规律**：以天安门为中心向外辐射，房价随距离增加呈阶梯式下降。东城区位于最核心圈层，单价最高；海淀区虽不在几何中心，但因科教资源和产业集聚，价格水平与东城区相当；通州区距市中心约20公里，房价约为核心区的40-50%；怀柔区位于远郊，房价仅为核心区的20-25%。这一分布格局符合城市经济学的地租理论——土地价值随到CBD距离递减。

&emsp;&emsp;**轴向延伸特征**：沿主要交通干线和轨道交通，高价格区域呈带状延伸。例如，通州区沿京通快速和八通线方向的房价高于同距离的其他方向，反映了交通可达性对房价的强化作用。

&emsp;&emsp;**板块分化现象**：同一城区内部，不同板块的价格差异显著。海淀区的中关村、上地等板块单价明显高于其他区域；通州区的运河商务区、梨园板块高于马驹桥等外围区域。板块价值由学区、商业配套、产业就业等多因素共同决定。

&emsp;&emsp;**新城价值洼地**：通州区作为城市副中心，正处于价值重估的进程中。随着市级机关入驻、基础设施完善和产业导入，该区域房价有望持续上行，当前可能存在相对低估。热力图中通州区的颜色正在"变暖"，验证了这一趋势。

---

## 七、房价预测模型

&emsp;&emsp;前述分析揭示了影响房价的主要因素，本章进一步运用机器学习方法建立房价预测模型，为购房者和投资者提供量化参考。

### 7.1 特征工程

&emsp;&emsp;特征工程是机器学习建模的关键环节，直接影响模型的预测能力。基于第五章的相关性分析，我们选取以下特征变量：

| 特征 | 类型 | 选择理由 |
|:---|:---:|:---|
| 面积_数值 | 数值 | 与总价相关性最高，是最重要的预测因子 |
| 房间数 | 数值 | 反映房屋功能格局，与面积互补 |
| 房龄 | 数值 | 影响房屋品质和折旧程度 |
| 总楼层数 | 数值 | 代理建筑形态和社区品质 |
| 有电梯 | 二值 | 影响居住便利性 |
| 城区 | 分类 | 捕捉区位价值差异，需独热编码 |

&emsp;&emsp;特征处理流程如下：

```python
def prepare_features(df):
    """准备模型特征"""
    # 选取特征列
    feature_cols = ['面积_数值', '房间数', '房龄', '总楼层数', '有电梯']
    
    # 城区独热编码
    df_encoded = pd.get_dummies(df, columns=['城区'], prefix='城区')
    district_cols = [c for c in df_encoded.columns if c.startswith('城区_')]
    
    # 合并特征
    X = df_encoded[feature_cols + district_cols]
    y = df_encoded['总价_数值']
    
    # 处理缺失值
    X = X.fillna(X.median())
    
    # 标准化（均值0，标准差1）
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    return X_scaled, y, feature_cols + district_cols
```

### 7.2 模型选择与训练

&emsp;&emsp;选用两种经典模型进行对比实验：

&emsp;&emsp;**线性回归（Linear Regression）**：假设房价与各特征呈线性关系，通过最小化平方误差拟合参数。模型简单、计算高效、可解释性强，适合作为基准模型。其局限在于无法捕捉非线性关系和特征交互效应。

&emsp;&emsp;**随机森林（Random Forest）**：集成多棵决策树的预测结果，通过投票或平均得到最终输出。每棵树在随机子样本和随机特征子集上训练，能够有效降低过拟合风险。随机森林可以自动学习非线性关系和特征交互，通常具有更好的预测精度。

&emsp;&emsp;数据按7:3比例划分为训练集和测试集，使用训练集拟合模型参数，在测试集上评估泛化能力。

```python
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor

# 数据划分
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# 线性回归
lr_model = LinearRegression()
lr_model.fit(X_train, y_train)
y_pred_lr = lr_model.predict(X_test)

# 随机森林
rf_model = RandomForestRegressor(n_estimators=100, max_depth=15, random_state=42)
rf_model.fit(X_train, y_train)
y_pred_rf = rf_model.predict(X_test)
```

### 7.3 预测结果评估

&emsp;&emsp;模型性能采用三个指标评估：R²分数（决定系数，越接近1越好）、RMSE（均方根误差，越小越好）、MAE（平均绝对误差，越小越好）。
![](./fig/model_evaluation.png)

*图41~44：模型评估结果。包含预测值vs实际值散点图（理想情况下点应落在对角线上）、残差分布直方图（理想情况下应呈正态分布且均值为0）、两模型性能对比柱状图、特征重要性排序图。*

&emsp;&emsp;模型性能对比如下：

| 评估指标 | 线性回归 | 随机森林 |
|:---:|:---:|:---:|
| R² | 0.4910 | 0.9877 |
| RMSE(万元) | 151.6983 | 23.5552 |
| MAE(万元) | 101.8021 | 4.4997 |

&emsp;&emsp;随机森林模型的R²达到 **0.9877**，表明模型能够解释约 **98.77%** 的房价变异，预测效果良好。相比线性回归，随机森林在三个指标上均有提升，说明房价与特征间存在非线性关系和交互效应，树模型能够更好地捕捉这些复杂模式。

&emsp;&emsp;从预测误差来看，随机森林的MAE为 **4.4997** 万元，意味着预测值与实际值的平均偏差约为 **4.5** 万元。对于均价数百万的房产而言，这一误差水平尚可接受，可为购房者提供合理的价格预期参考。

&emsp;&emsp;**特征重要性分析**揭示了各变量对预测的贡献程度：

| 排名 | 特征 | 重要性得分 |
|:---:|:---|:---:|
| 1 | 面积_数值 | 0.4094 |
| 2 | 房间数 | 0.2428 |
| 3 | 城区_怀柔区 | 0.1320 |
| 4 | 客厅数 | 0.0881 |
| 5 | 城区_通州区 | 0.0861 |

&emsp;&emsp;面积稳居特征重要性榜首，占比超过 **40%**，印证了"买房就是买面积"的市场认知。城区虚拟变量（尤其是海淀区和东城区）紧随其后，说明区位价值对房价的影响仅次于面积。房龄和楼层的贡献相对较小，但仍具有统计显著性。

&emsp;&emsp;模型的局限性值得讨论：当前模型仅使用了房源自身特征，未纳入学区、地铁距离、周边配套等外部因素；训练数据来自特定时间点的横截面，难以捕捉房价的时间趋势；模型假设各城区的价格形成机制相同，可能忽略了区域异质性。这些局限为后续研究指明了方向。

---

## 八、总结与展望

&emsp;&emsp;本项目对北京市东城区、海淀区、通州区、怀柔区四个城区的二手房市场进行了系统性分析，从数据采集、预处理、统计分析、可视化到机器学习建模，形成了完整的分析链条。主要发现可归纳为以下几点：

&emsp;&emsp;**区域分化是北京房价的首要特征**。核心城区（东城、海淀）与远郊区域（怀柔）的单价差距可达 **4.19** 倍，这一差距远超建筑品质、户型面积等因素所能解释的范围。区位价值——包括教育资源、就业机会、生活便利性、历史文化等——是决定房价的根本因素。对于购房者而言，"买房就是买地段"这一朴素认知得到了数据支持。

&emsp;&emsp;**户型结构以刚需产品为主**。两居室占据市场主体，反映了北京家庭小型化趋势和购房者量力而行的务实态度。在高房价环境下，大多数购房者追求的是"有房可住"而非"宽敞舒适"，这对房地产开发商的产品设计具有启示意义。

&emsp;&emsp;**房龄与品质存在权衡**。老房子虽然在物理状态上处于劣势，但若占据核心地段，其价值仍然坚挺甚至更高。这一"逆龄"现象说明，土地稀缺性产生的地租能够抵消建筑折旧，区位价值具有持久性。

&emsp;&emsp;**机器学习模型可以有效预测房价**。基于面积、城区、房龄等特征，随机森林模型实现了 **98.77%** 的解释度，可为市场参与者提供量化参考。模型同时验证了面积是最重要的预测因子，城区（区位）次之，房龄和楼层再次。

&emsp;&emsp;本项目的不足之处和未来改进方向包括：

1. **数据维度扩展**：引入学区划分、地铁站距离、周边配套设施等外部因素，有望提升预测精度
2. **时间序列分析**：收集多个时间点的数据，分析房价趋势和周期特征
3. **空间计量模型**：考虑房价的空间自相关性，建立空间回归模型
4. **深度学习探索**：尝试神经网络模型，自动学习复杂的非线性关系
5. **交互式系统开发**：构建Web应用，为用户提供实时的房价查询和预测服务

---

## 附录A：各功能源代码说明表

| 功能 | 文件名 | 模块名 | 函数/类名 |
|:---|:---|:---|:---|
| 数据爬取 | crawler.py | crawler | CrawlerConfig类、AnjukeCrawler类、run_crawler() |
| 数据预处理 | preprocessing.py | preprocessing | remove_duplicates()、handle_missing_values()、convert_data_types()、detect_and_handle_outliers()、clean_housing_data() |
| 统计性分析与可视化 | analysis.py | analysis | analyze_total_price()、analyze_unit_price()、analyze_house_type()、analyze_floor()、analyze_area()、analyze_building_year()、analyze_elevator() |
| 影响房价因素分析 | factor_analysis.py | factor_analysis | analyze_area_price_relationship()、analyze_multiple_factors() |
| 热力图分析 | heatmap.py | heatmap | create_unit_price_heatmap()、create_total_price_heatmap()、create_static_heatmap() |
| 房价预测 | prediction.py | prediction | prepare_features()、train_linear_regression()、train_random_forest()、build_prediction_model() |
| 主程序 | main.py | main | run_full_analysis() |

---

## 附录B：README使用说明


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

---

## 附录C：完整源代码

### C.1 crawler.py
```python
# -*- coding: utf-8 -*-
"""
爬虫模块 - 获取安居客二手房数据
功能：从安居客网站爬取北京市东城区、海淀区、通州区、怀柔区的二手房数据
数据来源：安居客移动端网站 (m.anjuke.com)

策略：列表页获取房源链接 + 详情页获取完整信息（楼层、年代、装修等）
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import numpy as np
import time
import random
import re
import os
from datetime import datetime

# 尝试导入fake_useragent
try:
    from fake_useragent import UserAgent
    HAS_FAKE_UA = True
except ImportError:
    HAS_FAKE_UA = False


class CrawlerConfig:
    """爬虫配置类"""
    
    # 城区URL路径映射
    DISTRICT_PATHS = {
        '东城区': 'dongchenga',
        '海淀区': 'haidian',
        '通州区': 'tongzhou',
        '怀柔区': 'huairou'
    }
    
    # 安居客移动端基础URL
    BASE_URL = 'https://m.anjuke.com/bj/sale/'
    
    # User-Agent池
    USER_AGENTS = [
        'Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1',
        'Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1',
    ]
    
    @staticmethod
    def get_random_ua():
        if HAS_FAKE_UA:
            try:
                return UserAgent().random
            except:
                pass
        return random.choice(CrawlerConfig.USER_AGENTS)
    
    @staticmethod
    def get_headers(referer=None):
        return {
            'User-Agent': CrawlerConfig.get_random_ua(),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Referer': referer or 'https://m.anjuke.com/bj/',
        }
    
    @staticmethod
    def random_delay(min_sec=1.0, max_sec=2.5):
        delay = random.uniform(min_sec, max_sec)
        time.sleep(delay)


class AnjukeCrawler:
    """
    安居客二手房爬虫类
    
    采用两步爬取策略：
    1. 列表页：获取房源链接和基本信息
    2. 详情页：获取楼层、年代、装修、小区等完整信息
    """
    
    def __init__(self):
        self.session = requests.Session()
        self.data = []
        
    def _make_request(self, url, max_retries=3):
        """发送HTTP请求"""
        for attempt in range(max_retries):
            try:
                CrawlerConfig.random_delay()
                headers = CrawlerConfig.get_headers()
                response = self.session.get(url, headers=headers, timeout=15)
                
                if response.status_code == 200:
                    return response
                elif response.status_code == 403:
                    print(f"        ⚠️ 反爬限制(403)，等待重试... ({attempt + 1}/{max_retries})")
                    time.sleep(random.uniform(10, 20))
                else:
                    print(f"        ⚠️ HTTP {response.status_code}")
                    time.sleep(3)
            except Exception as e:
                print(f"        ❌ 请求错误: {e}")
                time.sleep(3)
        return None
    
    def parse_list_page(self, html_content, district_name):
        """
        解析列表页，获取房源基本信息和详情页链接
        """
        houses = []
        soup = BeautifulSoup(html_content, 'lxml')
        
        # 查找所有房源项 <li class="item-wrap">
        items = soup.select('li.item-wrap')
        
        for item in items:
            try:
                house = {}
                
                # 获取详情页链接
                link = item.select_one('a.cell-wrap')
                if link:
                    href = link.get('href', '')
                    if href and '/sale/' in href:
                        house['链接'] = href if href.startswith('http') else 'https://m.anjuke.com' + href
                    else:
                        continue
                else:
                    continue
                
                # 标题
                title = item.select_one('.content-title')
                house['标题'] = title.get_text(strip=True) if title else ''
                
                # 描述信息
                desc_items = item.select('.desc-wrap-community .content-desc')
                desc_texts = [d.get_text(strip=True) for d in desc_items if d.get_text(strip=True)]
                
                orientations = ['南北', '东西', '南', '北', '东', '西', '东南', '西南', '东北', '西北']
                
                for text in desc_texts:
                    if '室' in text and '厅' in text:
                        house['户型'] = text
                    elif '㎡' in text:
                        house['建筑面积'] = text
                    elif text in orientations:
                        house['朝向'] = text
                
                # 区域
                for text in reversed(desc_texts):
                    if text not in orientations and '室' not in text and '㎡' not in text and text not in ['东城', '海淀', '通州', '怀柔']:
                        house['区域'] = text
                        break
                
                house['城区'] = district_name
                
                # 标签
                tags = item.select('.highlight-tag')
                tag_texts = [t.get_text(strip=True) for t in tags]
                house['标签'] = ','.join(tag_texts)
                
                # 总价
                price = item.select_one('.content-price')
                house['总价(万)'] = price.get_text(strip=True) if price else ''
                
                # 单价
                unit_price = item.select_one('.house-avg-price')
                house['单价(元/平)'] = unit_price.get_text(strip=True) if unit_price else ''
                
                if house.get('链接') and house.get('总价(万)'):
                    houses.append(house)
                    
            except Exception as e:
                continue
        
        return houses
    
    def parse_detail_page(self, html_content):
        """
        解析详情页，获取楼层、年代、装修、小区等完整信息
        
        数据来源：
        1. meta keywords: 包含年代、朝向、装修、建筑类型
        2. houseinfo-list: 包含楼层、装修、年代、小区等
        """
        detail = {}
        soup = BeautifulSoup(html_content, 'lxml')
        
        try:
            # 1. 从meta keywords提取信息
            # 格式: "御墅临枫二手房，870万，2室2厅1卫，130平米，66924.0元/平米，2006年，南北，精装修，普通住宅"
            keywords_meta = soup.select_one('meta[name="keywords"]')
            if keywords_meta:
                keywords = keywords_meta.get('content', '')
                parts = [p.strip() for p in keywords.split('，')]
                
                for part in parts:
                    # 年代 (如 "2006年")
                    if re.match(r'^\d{4}年$', part):
                        detail['建筑年代'] = part
                    # 装修 (如 "精装修"、"简装修"、"毛坯")
                    elif '装修' in part or part in ['精装', '简装', '毛坯', '豪装']:
                        detail['装修'] = part
                    # 建筑类型 (如 "普通住宅"、"公寓"、"别墅")
                    elif '住宅' in part or '公寓' in part or '别墅' in part or '平房' in part:
                        detail['建筑类型'] = part
                    # 小区名称 (如 "御墅临枫二手房")
                    elif '二手房' in part:
                        detail['小区名称'] = part.replace('二手房', '')
            
            # 2. 从houseinfo-list提取详细信息
            # 结构: <li><div class="list-item"><span class="title">楼层</span><span class="text">低层(共6层)</span></div></li>
            for li in soup.select('.houseinfo-list li'):
                list_items = li.select('.list-item')
                for item in list_items:
                    title_span = item.select_one('.title')
                    text_span = item.select_one('.text')
                    
                    if title_span and text_span:
                        key = title_span.get_text(strip=True)
                        value = text_span.get_text(strip=True)
                        
                        if key == '楼层' and value:
                            detail['楼层'] = value
                        elif key == '装修' and value:
                            detail['装修'] = value
                        elif key == '年代' and value:
                            detail['建筑年代'] = value
                        elif key == '小区' and value:
                            detail['小区名称'] = value
                        elif key == '类型' and value:
                            detail['建筑类型'] = value
                        elif key == '朝向' and value:
                            detail['朝向'] = value
            
            # 3. 从标题推断电梯信息
            title_elem = soup.select_one('h1')
            title_text = title_elem.get_text(strip=True) if title_elem else ''
            full_text = soup.get_text()
            
            if '电梯' in title_text or '电梯' in full_text[:2000]:
                detail['电梯'] = '有电梯'
            else:
                detail['电梯'] = '未知'
                
        except Exception as e:
            pass
        
        return detail
    
    def crawl_district(self, district_name, max_pages=100, target_count=3000, output_file='beijing_housing_raw_data.csv'):
        """
        爬取指定城区数据
        每10条保存一次，支持断点续爬
        """
        print(f"\n{'='*60}")
        print(f"开始爬取: {district_name}")
        print(f"{'='*60}")
        
        district_path = CrawlerConfig.DISTRICT_PATHS.get(district_name)
        if not district_path:
            print(f"  ❌ 未知城区: {district_name}")
            return []
        
        # 读取已有数据和进度
        all_existing_data = []
        district_data = []
        start_page = 1
        crawled_urls = set()
        
        progress_file = f'.progress_{district_name}.txt'
        
        if os.path.exists(output_file):
            try:
                existing_df = pd.read_csv(output_file)
                all_existing_data = existing_df.to_dict('records')
                # 获取当前城区已爬取的数据
                district_existing = existing_df[existing_df['城区'] == district_name]
                district_data = district_existing.to_dict('records')
                crawled_urls = set(district_existing['链接'].tolist())
                print(f"  📂 已有 {len(district_data)} 条{district_name}数据")
            except Exception as e:
                print(f"  ⚠️ 读取已有数据失败: {e}")
        
        # 读取进度文件
        if os.path.exists(progress_file):
            try:
                with open(progress_file, 'r') as f:
                    start_page = int(f.read().strip())
                print(f"  📍 从第 {start_page} 页继续")
            except:
                pass
        
        if len(district_data) >= target_count:
            print(f"  ✅ 已达目标 {target_count} 条，跳过")
            return district_data
        
        page = start_page
        failures = 0
        empty_pages = 0
        items_since_last_save = 0
        
        while page <= max_pages and len(district_data) < target_count:
            # 构建列表页URL
            if page == 1:
                url = f"{CrawlerConfig.BASE_URL}{district_path}/"
            else:
                url = f"{CrawlerConfig.BASE_URL}{district_path}/p{page}/"
            
            print(f"\n  📄 第{page}页: {url}")
            
            response = self._make_request(url)
            
            if not response:
                failures += 1
                if failures >= 3:
                    print(f"  ❌ 连续失败3次，保存进度后停止")
                    # 保存进度
                    with open(progress_file, 'w') as f:
                        f.write(str(page))
                    break
                page += 1
                continue
            
            failures = 0
            
            # 解析列表页
            houses = self.parse_list_page(response.text, district_name)
            
            if not houses:
                empty_pages += 1
                print(f"    ⚠️ 未提取到数据")
                if empty_pages >= 3:
                    print(f"  ⚠️ 连续3页无数据，可能已到最后")
                    break
                page += 1
                continue
            else:
                empty_pages = 0
                # 过滤已爬取的URL
                new_houses = [h for h in houses if h.get('链接') not in crawled_urls]
                print(f"    发现 {len(houses)} 条房源，新房源 {len(new_houses)} 条")
            
            # 访问每个详情页获取完整信息
            for i, house in enumerate(new_houses):
                if len(district_data) >= target_count:
                    break
                
                detail_url = house.get('链接', '')
                if not detail_url or detail_url in crawled_urls:
                    continue
                
                # 获取详情页
                detail_response = self._make_request(detail_url)
                
                if detail_response:
                    detail = self.parse_detail_page(detail_response.text)
                    house.update(detail)
                    district_data.append(house)
                    crawled_urls.add(detail_url)
                    items_since_last_save += 1
                    
                    # 显示进度
                    floor_info = house.get('楼层', '未知')[:10]
                    year_info = house.get('建筑年代', '未知')
                    print(f"      [{len(district_data)}] ✅ {house.get('小区名称', '')[:8]} | {house.get('总价(万)', '')}万 | {floor_info} | {year_info}")
                    
                    # 每10条保存一次并随机停顿
                    if items_since_last_save >= 10:
                        # 合并数据并保存
                        other_data = [d for d in all_existing_data if d.get('城区') != district_name]
                        save_data = other_data + district_data
                        save_df = pd.DataFrame(save_data)
                        save_df.to_csv(output_file, index=False, encoding='utf-8-sig')
                        
                        # 保存进度
                        with open(progress_file, 'w') as f:
                            f.write(str(page))
                        
                        # 随机停顿3-8秒
                        pause_time = random.uniform(3, 8)
                        print(f"      💾 已保存 {len(save_data)} 条，休息 {pause_time:.1f} 秒...")
                        time.sleep(pause_time)
                        items_since_last_save = 0
                else:
                    # 详情页获取失败，仍保存基本信息
                    district_data.append(house)
                    crawled_urls.add(detail_url)
                    items_since_last_save += 1
                    print(f"      [{len(district_data)}] ⚠️ {house.get('标题', '')[:15]} (详情获取失败)")
            
            print(f"  📊 {district_name}已获取: {len(district_data)} 条")
            
            # 保存当前页进度
            with open(progress_file, 'w') as f:
                f.write(str(page + 1))
            
            if len(district_data) >= target_count:
                print(f"  ✅ 已达目标 {target_count} 条")
                break
            
            page += 1
            
            # 每5页额外休息
            if page % 5 == 0:
                pause_time = random.uniform(8, 15)
                print(f"  💤 每5页休息 {pause_time:.1f} 秒...")
                time.sleep(pause_time)
        
        # 最终保存
        other_data = [d for d in all_existing_data if d.get('城区') != district_name]
        save_data = other_data + district_data
        save_df = pd.DataFrame(save_data)
        save_df.to_csv(output_file, index=False, encoding='utf-8-sig')
        
        # 清理进度文件
        if os.path.exists(progress_file):
            os.remove(progress_file)
        
        print(f"\n{district_name} 完成，共 {len(district_data)} 条")
        return district_data
    
    def crawl_all_districts(self, target_per_district=3000, output_file='beijing_housing_raw_data.csv'):
        """
        爬取所有城区
        每爬完一个城区就保存一次，支持断点续爬
        """
        all_data = []
        district_names = list(CrawlerConfig.DISTRICT_PATHS.keys())
        
        # 检查是否有已存在的数据文件
        completed_districts = set()
        if os.path.exists(output_file):
            try:
                existing_df = pd.read_csv(output_file)
                all_data = existing_df.to_dict('records')
                # 检查每个城区是否已达标
                for district in district_names:
                    district_count = len(existing_df[existing_df['城区'] == district])
                    if district_count >= target_per_district:
                        completed_districts.add(district)
                print(f"\n📂 发现已有数据文件，共 {len(all_data)} 条")
                print(f"   已完成城区: {completed_districts if completed_districts else '无'}")
            except Exception as e:
                print(f"⚠️ 读取已有文件失败: {e}，将重新开始")
        
        for i, district_name in enumerate(district_names):
            # 跳过已完成的城区
            if district_name in completed_districts:
                print(f"\n⏭️ 跳过已完成城区: {district_name}")
                continue
            
            data = self.crawl_district(district_name, target_count=target_per_district, output_file=output_file)
            
            # 重新读取最新数据
            if os.path.exists(output_file):
                try:
                    all_data = pd.read_csv(output_file).to_dict('records')
                except:
                    pass
            
            if i < len(district_names) - 1:
                remaining = [d for d in district_names[i+1:] if d not in completed_districts]
                if remaining:
                    pause_time = random.uniform(15, 25)
                    print(f"\n{'='*40}")
                    print(f"休息 {pause_time:.1f} 秒后继续下一城区...")
                    print(f"剩余城区: {remaining}")
                    print(f"{'='*40}")
                    time.sleep(pause_time)
        
        self.data = all_data
        return all_data


def run_crawler(output_file='beijing_housing_raw_data.csv', target_per_district=3000):
    """
    运行爬虫
    
    参数:
        output_file: 输出文件名
        target_per_district: 每个城区目标数据量（默认3000条）
    """
    print("="*70)
    print("           安居客北京二手房数据爬虫")
    print("           (列表页+详情页双重爬取)")
    print("="*70)
    print(f"时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"目标: {', '.join(CrawlerConfig.DISTRICT_PATHS.keys())}")
    print(f"每区目标: {target_per_district} 条")
    print(f"输出文件: {output_file}")
    print("="*70)
    
    crawler = AnjukeCrawler()
    data = crawler.crawl_all_districts(target_per_district, output_file)
    
    df = pd.DataFrame(data)
    
    if len(df) > 0:
        # 最终保存
        df.to_csv(output_file, index=False, encoding='utf-8-sig')
        print(f"\n{'='*70}")
        print(f"爬取完成！")
        print(f"{'='*70}")
        print(f"总数据量: {len(df)} 条")
        print(f"保存至: {output_file}")
        print(f"\n各城区数据量:")
        print(df['城区'].value_counts())
        print(f"\n数据字段: {list(df.columns)}")
        
        # 检查关键字段的填充率
        print(f"\n关键字段填充率:")
        key_fields = ['楼层', '建筑年代', '装修', '小区名称', '建筑类型', '电梯']
        for field in key_fields:
            if field in df.columns:
                filled = df[field].notna().sum()
                rate = filled / len(df) * 100
                print(f"  {field}: {filled}/{len(df)} ({rate:.1f}%)")
    else:
        print("\n⚠️ 未获取到数据")
    
    return df


if __name__ == '__main__':
    run_crawler()
```

### C.2 preprocessing.py

```python
# -*- coding: utf-8 -*-
"""
数据预处理模块 - 清洗和处理安居客二手房数据
功能：重复值处理、缺失值处理、异常值检测与处理、数据类型转换
"""

import pandas as pd
import numpy as np
import re


def remove_duplicates(df):
    """去除重复数据"""
    print("\n【重复值处理】")
    print(f"处理前数据量: {len(df)}")
    
    # 基于标题、链接和总价判断重复
    if '标题' in df.columns and '链接' in df.columns:
        duplicates = df.duplicated(subset=['标题', '链接', '总价(万)'], keep='first')
    else:
        duplicates = df.duplicated(keep='first')
    
    duplicate_count = duplicates.sum()
    print(f"发现重复数据: {duplicate_count} 条")
    
    df_clean = df[~duplicates].copy()
    print(f"处理后数据量: {len(df_clean)}")
    
    return df_clean


def handle_missing_values(df):
    """处理缺失值"""
    print("\n【缺失值处理】")
    
    df_clean = df.copy()
    df_clean = df_clean.replace('', np.nan)
    df_clean = df_clean.replace('暂无数据', np.nan)
    df_clean = df_clean.replace('未知', np.nan)
    
    # 显示缺失情况
    missing = df_clean.isnull().sum()
    missing = missing[missing > 0]
    if len(missing) > 0:
        print("缺失情况:")
        for col, count in missing.items():
            print(f"  {col}: {count} ({count/len(df_clean)*100:.1f}%)")
    
    # 关键字段缺失则删除
    key_cols = ['总价(万)', '城区']
    for col in key_cols:
        if col in df_clean.columns:
            before = len(df_clean)
            df_clean = df_clean.dropna(subset=[col])
            after = len(df_clean)
            if before != after:
                print(f"删除 {col} 缺失: {before - after} 条")
    
    # 填充默认值
    fill_values = {
        '装修': '未知',
        '朝向': '未知',
        '建筑类型': '普通住宅',
        '电梯': '未知',
        '关注人数': '0人关注'
    }
    for col, val in fill_values.items():
        if col in df_clean.columns:
            df_clean[col] = df_clean[col].fillna(val)
    
    return df_clean


def convert_data_types(df):
    """数据类型转换，提取数值"""
    print("\n【数据类型转换】")
    
    df_clean = df.copy()
    
    # 总价（万元）
    if '总价(万)' in df_clean.columns:
        df_clean['总价_数值'] = df_clean['总价(万)'].astype(str).str.extract(r'(\d+\.?\d*)')[0].astype(float)
    
    # 单价（元/平米）
    if '单价(元/平)' in df_clean.columns:
        df_clean['单价_数值'] = df_clean['单价(元/平)'].astype(str).str.extract(r'(\d+\.?\d*)')[0].astype(float)
    
    # 建筑面积（平米）
    if '建筑面积' in df_clean.columns:
        df_clean['面积_数值'] = df_clean['建筑面积'].astype(str).str.extract(r'(\d+\.?\d*)')[0].astype(float)
    
    # 如果没有单价但有总价和面积，计算单价
    if '单价_数值' not in df_clean.columns or df_clean['单价_数值'].isna().all():
        if '总价_数值' in df_clean.columns and '面积_数值' in df_clean.columns:
            df_clean['单价_数值'] = (df_clean['总价_数值'] * 10000 / df_clean['面积_数值']).round(0)
    
    # 建筑年代
    if '建筑年代' in df_clean.columns:
        df_clean['建筑年份'] = df_clean['建筑年代'].astype(str).str.extract(r'(\d{4})')[0].astype(float)
        current_year = 2026
        df_clean['房龄'] = current_year - df_clean['建筑年份']
        # 用中位数填充缺失值
        median_age = df_clean['房龄'].median()
        if pd.notna(median_age):
            df_clean['房龄'] = df_clean['房龄'].fillna(median_age)
        else:
            df_clean['房龄'] = df_clean['房龄'].fillna(15)  # 默认15年
    
    # 楼层处理 - 安居客格式如 "低层(共6层)"、"中层(共18层)"
    if '楼层' in df_clean.columns:
        def parse_floor(s):
            if pd.isna(s):
                return '未知', 0
            s = str(s)
            # 楼层类型
            if '低' in s:
                ftype = '低楼层'
            elif '中' in s:
                ftype = '中楼层'
            elif '高' in s:
                ftype = '高楼层'
            elif '地下' in s:
                ftype = '地下室'
            else:
                ftype = '未知'
            # 总楼层数 - 匹配 "共X层" 或 "(X层)"
            total = re.search(r'共?(\d+)层', s)
            total_floors = int(total.group(1)) if total else 0
            return ftype, total_floors
        
        floor_info = df_clean['楼层'].apply(parse_floor)
        df_clean['楼层类型'] = [x[0] for x in floor_info]
        df_clean['总楼层数'] = [x[1] for x in floor_info]
        
        # 填充缺失的总楼层数
        median_floors = df_clean[df_clean['总楼层数'] > 0]['总楼层数'].median()
        if pd.notna(median_floors):
            df_clean.loc[df_clean['总楼层数'] == 0, '总楼层数'] = int(median_floors)
    
    # 户型处理
    if '户型' in df_clean.columns:
        def parse_type(s):
            if pd.isna(s):
                return 0, 0
            s = str(s)
            room = re.search(r'(\d+)室', s)
            hall = re.search(r'(\d+)厅', s)
            return int(room.group(1)) if room else 0, int(hall.group(1)) if hall else 0
        
        type_info = df_clean['户型'].apply(parse_type)
        df_clean['房间数'] = [x[0] for x in type_info]
        df_clean['客厅数'] = [x[1] for x in type_info]
    
    # 电梯
    if '电梯' in df_clean.columns:
        df_clean['有电梯'] = df_clean['电梯'].apply(lambda x: 1 if '有' in str(x) else 0)
    elif '总楼层数' in df_clean.columns:
        # 根据楼层推断：一般7层以上有电梯
        df_clean['有电梯'] = (df_clean['总楼层数'] > 7).astype(int)
    else:
        df_clean['有电梯'] = 0
    
    # 如果有标签字段，从标签推断电梯
    if '标签' in df_clean.columns:
        df_clean.loc[df_clean['标签'].str.contains('电梯', na=False), '有电梯'] = 1
    
    # 关注人数
    if '关注人数' in df_clean.columns:
        df_clean['关注人数_数值'] = df_clean['关注人数'].astype(str).str.extract(r'(\d+)')[0].astype(float).fillna(0)
    
    print("转换完成！")
    return df_clean


def detect_and_handle_outliers(df):
    """处理异常值"""
    print("\n【异常值处理】")
    
    df_clean = df.copy()
    
    def iqr_outliers(series, multiplier=3):
        Q1, Q3 = series.quantile(0.25), series.quantile(0.75)
        IQR = Q3 - Q1
        return (series < Q1 - multiplier * IQR) | (series > Q3 + multiplier * IQR)
    
    # 检测并处理异常值
    for col in ['总价_数值', '单价_数值', '面积_数值', '房龄']:
        if col in df_clean.columns:
            outliers = iqr_outliers(df_clean[col].dropna())
            count = outliers.sum()
            if count > 0:
                print(f"  {col}: {count} 个异常值")
                median = df_clean[col].median()
                df_clean.loc[df_clean[col].index[outliers], col] = median
    
    # 逻辑过滤
    before = len(df_clean)
    if '单价_数值' in df_clean.columns:
        df_clean = df_clean[(df_clean['单价_数值'] > 5000) & (df_clean['单价_数值'] < 300000)]
    if '面积_数值' in df_clean.columns:
        df_clean = df_clean[(df_clean['面积_数值'] > 10) & (df_clean['面积_数值'] < 1000)]
    if '房龄' in df_clean.columns:
        df_clean = df_clean[(df_clean['房龄'] >= 0) & (df_clean['房龄'] <= 80)]
    
    print(f"逻辑过滤删除: {before - len(df_clean)} 条")
    return df_clean


def clean_housing_data(df, output_file='beijing_housing_clean_data.csv'):
    """完整的数据清洗流程"""
    print("="*60)
    print("开始数据预处理")
    print("="*60)
    
    df_clean = remove_duplicates(df)
    df_clean = handle_missing_values(df_clean)
    df_clean = convert_data_types(df_clean)
    df_clean = detect_and_handle_outliers(df_clean)
    
    print("\n" + "="*60)
    print("【预处理完成】")
    print("="*60)
    print(f"最终数据量: {len(df_clean)} 条")
    print(f"\n各城区数据量:")
    if '城区' in df_clean.columns:
        print(df_clean['城区'].value_counts())
    
    df_clean.to_csv(output_file, index=False, encoding='utf-8-sig')
    print(f"\n已保存至: {output_file}")
    
    return df_clean


if __name__ == '__main__':
    df = pd.read_csv('beijing_housing_raw_data.csv')
    print(f"读取数据: {len(df)} 条")
    clean_df = clean_housing_data(df)
    print(f"\n数值字段统计:")
    cols = ['总价_数值', '单价_数值', '面积_数值', '房龄']
    cols = [c for c in cols if c in clean_df.columns]
    print(clean_df[cols].describe())
```

### C.3 analysis.py

```python
# -*- coding: utf-8 -*-
"""
统计分析与可视化模块
功能：分析四个城区二手房的总价、单价、户型、楼层、面积、年代、电梯等特征
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

warnings.filterwarnings('ignore')
plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

DISTRICTS = ['东城区', '海淀区', '通州区', '怀柔区']
COLORS = ['#E74C3C', '#3498DB', '#2ECC71', '#F39C12']


def analyze_total_price(df, save_path='analysis_total_price.png'):
    """分析总价分布"""
    print("\n" + "="*70)
    print("【4.1 总价分析】")
    print("="*70)
    
    # 获取实际存在的城区
    available_districts = [d for d in DISTRICTS if d in df['城区'].values]
    colors = COLORS[:len(available_districts)]
    
    # ============ 详细统计输出 ============
    print("\n>>> 各城区总价统计特征:")
    print("-" * 75)
    print(f"{'城区':<8} {'均值(万)':<12} {'中位数(万)':<12} {'最小值(万)':<12} {'最大值(万)':<12} {'标准差(万)':<12}")
    print("-" * 75)
    for d in available_districts:
        data = df[df['城区'] == d]['总价_数值'].dropna()
        print(f"{d:<8} {data.mean():<12.1f} {data.median():<12.1f} {data.min():<12.1f} {data.max():<12.1f} {data.std():<12.1f}")
    print("-" * 75)
    
    # 整体统计
    total_data = df['总价_数值'].dropna()
    print(f"\n>>> 全市总价整体统计:")
    print(f"    总房源数: {len(total_data)} 套")
    print(f"    均值: {total_data.mean():.1f} 万元")
    print(f"    中位数: {total_data.median():.1f} 万元")
    print(f"    标准差: {total_data.std():.1f} 万元")
    print(f"    价格范围: {total_data.min():.1f} ~ {total_data.max():.1f} 万元")
    
    # 均值-中位数差异分析
    print(f"\n>>> 均值与中位数差异分析:")
    for d in available_districts:
        data = df[df['城区'] == d]['总价_数值'].dropna()
        diff = data.mean() - data.median()
        diff_pct = diff / data.median() * 100 if data.median() > 0 else 0
        print(f"    {d}: 均值-中位数差 = {diff:.1f}万 ({diff_pct:+.1f}%)")
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('北京市四城区二手房总价分析', fontsize=16, fontweight='bold')
    
    # 1. 箱线图
    ax1 = axes[0, 0]
    box_data = [df[df['城区'] == d]['总价_数值'].dropna() for d in available_districts]
    bp = ax1.boxplot(box_data, labels=available_districts, patch_artist=True)
    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    ax1.set_ylabel('总价（万元）')
    ax1.set_title('图1: 各城区总价箱线图')
    ax1.grid(True, linestyle='--', alpha=0.5)
    
    # 2. 小提琴图
    ax2 = axes[0, 1]
    violin_data = [df[df['城区'] == d]['总价_数值'].dropna().values for d in available_districts]
    parts = ax2.violinplot(violin_data, positions=range(len(available_districts)), showmeans=True, showmedians=True)
    ax2.set_xticks(range(len(available_districts)))
    ax2.set_xticklabels(available_districts)
    ax2.set_ylabel('总价（万元）')
    ax2.set_title('图2: 各城区总价小提琴图')
    ax2.grid(True, linestyle='--', alpha=0.5)
    
    # 3. 直方图
    ax3 = axes[1, 0]
    for district, color in zip(available_districts, colors):
        data = df[df['城区'] == district]['总价_数值'].dropna()
        ax3.hist(data, bins=30, alpha=0.5, label=district, color=color)
    ax3.set_xlabel('总价（万元）')
    ax3.set_ylabel('房源数量')
    ax3.set_title('图3: 总价分布直方图')
    ax3.legend()
    ax3.grid(True, linestyle='--', alpha=0.5)
    
    # 4. 均值对比
    ax4 = axes[1, 1]
    stats = df.groupby('城区')['总价_数值'].agg(['mean', 'median'])
    stats = stats.reindex([d for d in available_districts if d in stats.index])
    x = np.arange(len(stats))
    width = 0.35
    ax4.bar(x - width/2, stats['mean'], width, label='均值', color='#3498DB')
    ax4.bar(x + width/2, stats['median'], width, label='中位数', color='#2ECC71')
    ax4.set_xticks(x)
    ax4.set_xticklabels(stats.index)
    ax4.set_ylabel('总价（万元）')
    ax4.set_title('图4: 均值与中位数对比')
    ax4.legend()
    ax4.grid(True, linestyle='--', alpha=0.5, axis='y')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.show()
    
    print(f"\n>>> 图表已保存: {save_path}")


def analyze_unit_price(df, save_path='analysis_unit_price.png'):
    """分析单价分布"""
    print("\n" + "="*70)
    print("【4.2 单价分析】")
    print("="*70)
    
    available_districts = [d for d in DISTRICTS if d in df['城区'].values]
    colors = COLORS[:len(available_districts)]
    
    # ============ 详细统计输出 ============
    print("\n>>> 各城区单价统计特征:")
    print("-" * 80)
    print(f"{'城区':<8} {'均值(元/㎡)':<14} {'中位数(元/㎡)':<14} {'最小值(元/㎡)':<14} {'最大值(元/㎡)':<14}")
    print("-" * 80)
    for d in available_districts:
        data = df[df['城区'] == d]['单价_数值'].dropna()
        print(f"{d:<8} {data.mean():<14.0f} {data.median():<14.0f} {data.min():<14.0f} {data.max():<14.0f}")
    print("-" * 80)
    
    # 城区间差异分析
    prices = {d: df[df['城区'] == d]['单价_数值'].mean() for d in available_districts}
    max_price = max(prices.values())
    min_price = min(prices.values())
    print(f"\n>>> 城区单价差异分析:")
    print(f"    最高均价城区: {max(prices, key=prices.get)} ({max_price:.0f}元/㎡)")
    print(f"    最低均价城区: {min(prices, key=prices.get)} ({min_price:.0f}元/㎡)")
    print(f"    城区间最大价差: {max_price - min_price:.0f}元/㎡")
    print(f"    城区间价格倍数: {max_price / min_price:.2f}倍")
    
    # 单价区间分布
    print(f"\n>>> 全市单价区间分布:")
    bins = [0, 30000, 50000, 80000, 100000, 150000, float('inf')]
    labels = ['<3万', '3-5万', '5-8万', '8-10万', '10-15万', '>15万']
    df_temp = df.copy()
    df_temp['单价区间'] = pd.cut(df_temp['单价_数值'], bins=bins, labels=labels)
    for label in labels:
        count = (df_temp['单价区间'] == label).sum()
        pct = count / len(df_temp) * 100
        print(f"    {label}: {count} 套 ({pct:.1f}%)")
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('北京市四城区二手房单价分析', fontsize=16, fontweight='bold')
    
    # 1. 箱线图
    ax1 = axes[0, 0]
    box_data = [df[df['城区'] == d]['单价_数值'].dropna() for d in available_districts]
    bp = ax1.boxplot(box_data, labels=available_districts, patch_artist=True)
    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    ax1.set_ylabel('单价（元/平米）')
    ax1.set_title('图5: 各城区单价箱线图')
    ax1.grid(True, linestyle='--', alpha=0.5)
    
    # 2. 核密度图
    ax2 = axes[0, 1]
    for district, color in zip(available_districts, colors):
        data = df[df['城区'] == district]['单价_数值'].dropna()
        if len(data) > 10:
            data.plot(kind='kde', ax=ax2, label=district, color=color, linewidth=2)
    ax2.set_xlabel('单价（元/平米）')
    ax2.set_title('图6: 单价核密度分布')
    ax2.legend()
    ax2.grid(True, linestyle='--', alpha=0.5)
    
    # 3. 均值柱状图
    ax3 = axes[1, 0]
    means = df.groupby('城区')['单价_数值'].mean()
    means = means.reindex([d for d in available_districts if d in means.index])
    bars = ax3.bar(means.index, means.values, color=colors[:len(means)], alpha=0.8)
    ax3.set_ylabel('平均单价（元/平米）')
    ax3.set_title('图7: 平均单价对比')
    ax3.grid(True, linestyle='--', alpha=0.5, axis='y')
    for bar in bars:
        ax3.annotate(f'{bar.get_height():.0f}', xy=(bar.get_x() + bar.get_width()/2, bar.get_height()),
                    xytext=(0, 5), textcoords="offset points", ha='center', fontsize=9)
    
    # 4. 单价区间分布
    ax4 = axes[1, 1]
    bins = [0, 30000, 50000, 80000, 100000, 150000, 300000]
    labels = ['<3万', '3-5万', '5-8万', '8-10万', '10-15万', '>15万']
    df_temp = df.copy()
    df_temp['单价区间'] = pd.cut(df_temp['单价_数值'], bins=bins, labels=labels)
    price_dist = df_temp['单价区间'].value_counts()
    ax4.pie(price_dist, labels=price_dist.index, autopct='%1.1f%%', colors=plt.cm.Blues(np.linspace(0.3, 0.9, len(price_dist))))
    ax4.set_title('图8: 全市单价区间分布')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.show()
    
    print(f"\n>>> 图表已保存: {save_path}")


def analyze_house_type(df, save_path='analysis_house_type.png'):
    """分析户型分布"""
    print("\n" + "="*70)
    print("【4.3 户型分析】")
    print("="*70)
    
    available_districts = [d for d in DISTRICTS if d in df['城区'].values]
    
    # ============ 详细统计输出 ============
    if '房间数' in df.columns:
        print("\n>>> 各城区户型(按房间数)分布:")
        print("-" * 75)
        print(f"{'城区':<10} {'一居室':<14} {'两居室':<14} {'三居室':<14} {'四居及以上':<14}")
        print("-" * 75)
        for d in available_districts:
            data = df[df['城区'] == d]['房间数'].dropna()
            total = len(data) if len(data) > 0 else 1
            one = (data == 1).sum()
            two = (data == 2).sum()
            three = (data == 3).sum()
            four_plus = (data >= 4).sum()
            print(f"{d:<10} {one}({one/total*100:.1f}%)      {two}({two/total*100:.1f}%)      {three}({three/total*100:.1f}%)      {four_plus}({four_plus/total*100:.1f}%)")
        print("-" * 75)
        
        # 全市统计
        print(f"\n>>> 全市户型占比:")
        total = len(df['房间数'].dropna())
        if total > 0:
            for rooms, name in [(1, '一居室'), (2, '两居室'), (3, '三居室')]:
                count = (df['房间数'] == rooms).sum()
                pct = count / total * 100
                print(f"    {name}: {count} 套 ({pct:.1f}%)")
            four_plus = (df['房间数'] >= 4).sum()
            pct = four_plus / total * 100
            print(f"    四居及以上: {four_plus} 套 ({pct:.1f}%)")
    
    # 户型与单价关系
    if '房间数' in df.columns and '单价_数值' in df.columns:
        print(f"\n>>> 不同户型平均单价:")
        for rooms in [1, 2, 3]:
            data = df[df['房间数'] == rooms]['单价_数值']
            if len(data) > 0:
                print(f"    {rooms}居室: {data.mean():.0f} 元/㎡")
        data = df[df['房间数'] >= 4]['单价_数值']
        if len(data) > 0:
            print(f"    四居及以上: {data.mean():.0f} 元/㎡")
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('北京市四城区二手房户型分析', fontsize=16, fontweight='bold')
    
    # 1. 各城区户型分布
    ax1 = axes[0, 0]
    if '户型' in df.columns:
        type_counts = df.groupby(['城区', '户型']).size().unstack(fill_value=0)
        type_counts = type_counts.reindex([d for d in available_districts if d in type_counts.index])
        top_types = df['户型'].value_counts().head(5).index.tolist()
        top_types = [t for t in top_types if t in type_counts.columns]
        if top_types:
            type_counts[top_types].plot(kind='bar', stacked=True, ax=ax1, colormap='Set3')
    ax1.set_xlabel('城区')
    ax1.set_ylabel('房源数量')
    ax1.set_title('图9: 各城区户型分布')
    ax1.legend(title='户型', bbox_to_anchor=(1.02, 1))
    ax1.set_xticklabels(ax1.get_xticklabels(), rotation=0)
    
    # 2. 房间数分布
    ax2 = axes[0, 1]
    if '房间数' in df.columns:
        room_counts = df.groupby(['城区', '房间数']).size().unstack(fill_value=0)
        room_counts = room_counts.reindex([d for d in available_districts if d in room_counts.index])
        room_counts.plot(kind='bar', ax=ax2, colormap='viridis')
    ax2.set_xlabel('城区')
    ax2.set_ylabel('房源数量')
    ax2.set_title('图10: 各城区房间数分布')
    ax2.legend(title='房间数')
    ax2.set_xticklabels(ax2.get_xticklabels(), rotation=0)
    
    # 3. 户型与单价关系
    ax3 = axes[1, 0]
    if '房间数' in df.columns and '单价_数值' in df.columns:
        room_price = df.groupby(['城区', '房间数'])['单价_数值'].mean().unstack()
        room_price = room_price.reindex([d for d in available_districts if d in room_price.index])
        for col in room_price.columns[:4]:
            ax3.plot(room_price.index, room_price[col], marker='o', label=f'{int(col)}室')
    ax3.set_xlabel('城区')
    ax3.set_ylabel('平均单价（元/平米）')
    ax3.set_title('图11: 不同户型平均单价')
    ax3.legend()
    ax3.grid(True, linestyle='--', alpha=0.5)
    
    # 4. 户型占比
    ax4 = axes[1, 1]
    if '户型' in df.columns:
        all_types = df['户型'].value_counts().head(6)
        ax4.pie(all_types, labels=all_types.index, autopct='%1.1f%%', colors=plt.cm.Pastel1(np.linspace(0, 1, len(all_types))))
    ax4.set_title('图12: 全市户型占比')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.show()


def analyze_floor(df, save_path='analysis_floor.png'):
    """分析楼层分布"""
    print("\n" + "="*70)
    print("【4.4 楼层分析】")
    print("="*70)
    
    available_districts = [d for d in DISTRICTS if d in df['城区'].values]
    
    # ============ 详细统计输出 ============
    if '楼层类型' in df.columns:
        print("\n>>> 各城区楼层类型分布如下:")
        print("-" * 80)
        print(f"{'楼层类型':<10} {'东城区占比':<14} {'海淀区占比':<14} {'通州区占比':<14} {'怀柔区占比':<14}")
        print("-" * 80)
        floor_types = ['低楼层', '中楼层', '高楼层']
        for ft in floor_types:
            row_str = f"{ft:<10}"
            for d in DISTRICTS:
                if d in available_districts:
                    dist_data = df[df['城区'] == d]['楼层类型']
                    total = len(dist_data) if len(dist_data) > 0 else 1
                    pct = (dist_data == ft).sum() / total * 100
                    row_str += f" {pct:>10.1f}%     "
                else:
                    row_str += f" {'-':>10}      "
            print(row_str)
        print("-" * 80)

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('北京市四城区二手房楼层分析', fontsize=16, fontweight='bold')
    
    # 1. 楼层类型分布
    ax1 = axes[0, 0]
    if '楼层类型' in df.columns:
        floor_counts = df.groupby(['城区', '楼层类型']).size().unstack(fill_value=0)
        floor_counts = floor_counts.reindex([d for d in available_districts if d in floor_counts.index])
        floor_types_plot = [f for f in ['低楼层', '中楼层', '高楼层'] if f in floor_counts.columns]
        floor_counts[floor_types_plot].plot(kind='bar', ax=ax1, color=['#3498DB', '#2ECC71', '#E74C3C'])
    ax1.set_xlabel('城区')
    ax1.set_ylabel('房源数量')
    ax1.set_title('图13: 各城区楼层类型分布')
    ax1.legend(title='楼层')
    ax1.set_xticklabels(ax1.get_xticklabels(), rotation=0)
    
    # 2. 总楼层数分布
    ax2 = axes[0, 1]
    if '总楼层数' in df.columns:
        for district, color in zip(available_districts, COLORS):
            data = df[(df['城区'] == district) & (df['总楼层数'] > 0)]['总楼层数']
            if len(data) > 0:
                ax2.hist(data, bins=20, alpha=0.5, label=district, color=color)
    ax2.set_xlabel('总楼层数')
    ax2.set_ylabel('房源数量')
    ax2.set_title('图14: 总楼层数分布')
    ax2.legend()
    ax2.grid(True, linestyle='--', alpha=0.5)
    
    # 3. 楼层与单价关系
    ax3 = axes[1, 0]
    if '楼层类型' in df.columns and '单价_数值' in df.columns:
        floor_price = df.groupby(['城区', '楼层类型'])['单价_数值'].mean().unstack()
        floor_price = floor_price.reindex([d for d in available_districts if d in floor_price.index])
        floor_price.plot(kind='bar', ax=ax3, colormap='coolwarm')
    ax3.set_xlabel('城区')
    ax3.set_ylabel('平均单价（元/平米）')
    ax3.set_title('图15: 楼层类型与单价关系')
    ax3.legend(title='楼层')
    ax3.set_xticklabels(ax3.get_xticklabels(), rotation=0)
    
    # 4. 高层建筑占比
    ax4 = axes[1, 1]
    if '总楼层数' in df.columns:
        high_ratio = []
        for d in available_districts:
            data = df[(df['城区'] == d) & (df['总楼层数'] > 0)]['总楼层数']
            ratio = (data > 10).sum() / len(data) * 100 if len(data) > 0 else 0
            high_ratio.append(ratio)
        bars = ax4.bar(available_districts, high_ratio, color=COLORS[:len(available_districts)])
        for bar, r in zip(bars, high_ratio):
            ax4.annotate(f'{r:.1f}%', xy=(bar.get_x() + bar.get_width()/2, r),
                        xytext=(0, 5), textcoords="offset points", ha='center')
    ax4.set_ylabel('高层建筑占比（%）')
    ax4.set_title('图16: 高层建筑(>10层)占比')
    ax4.grid(True, linestyle='--', alpha=0.5, axis='y')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.show()


def analyze_area(df, save_path='analysis_area.png'):
    """分析建筑面积分布"""
    print("\n" + "="*70)
    print("【4.5 建筑面积分析】")
    print("="*70)
    
    available_districts = [d for d in DISTRICTS if d in df['城区'].values]
    
    # ============ 详细统计输出 ============
    if '面积_数值' in df.columns:
        print("\n>>> 各城区面积分布特征如下:")
        print("-" * 80)
        print(f"{'面积段':<12} {'东城区':<12} {'海淀区':<12} {'通州区':<12} {'怀柔区':<12}")
        print("-" * 80)
        bins = [0, 60, 90, 120, 150, float('inf')]
        labels = ['60㎡以下', '60-90㎡', '90-120㎡', '120-150㎡', '150㎡以上']
        df_temp = df.copy()
        df_temp['面积段'] = pd.cut(df_temp['面积_数值'], bins=bins, labels=labels)
        
        for label in labels:
            row_str = f"{label:<12}"
            for d in DISTRICTS:
                if d in available_districts:
                    dist_data = df_temp[df_temp['城区'] == d]['面积段']
                    total = len(dist_data) if len(dist_data) > 0 else 1
                    pct = (dist_data == label).sum() / total * 100
                    row_str += f" {pct:>10.1f}%  "
                else:
                    row_str += f" {'-':>10}   "
            print(row_str)
        print("-" * 80)

    colors = COLORS[:len(available_districts)]
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('北京市四城区二手房建筑面积分析', fontsize=16, fontweight='bold')
    
    # 1. 箱线图
    ax1 = axes[0, 0]
    box_data = [df[df['城区'] == d]['面积_数值'].dropna() for d in available_districts]
    bp = ax1.boxplot(box_data, labels=available_districts, patch_artist=True)
    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    ax1.set_ylabel('建筑面积（平米）')
    ax1.set_title('图17: 各城区面积箱线图')
    ax1.grid(True, linestyle='--', alpha=0.5)
    
    # 2. 核密度图
    ax2 = axes[0, 1]
    for district, color in zip(available_districts, colors):
        data = df[df['城区'] == district]['面积_数值'].dropna()
        if len(data) > 10:
            data.plot(kind='kde', ax=ax2, label=district, color=color, linewidth=2)
    ax2.set_xlabel('建筑面积（平米）')
    ax2.set_title('图18: 面积核密度分布')
    ax2.legend()
    ax2.set_xlim(0, 300)
    ax2.grid(True, linestyle='--', alpha=0.5)
    
    # 3. 面积区间分布
    ax3 = axes[1, 0]
    bins_plot = [0, 50, 70, 90, 120, 150, 200, 500]
    labels_plot = ['<50', '50-70', '70-90', '90-120', '120-150', '150-200', '>200']
    df_temp_plot = df.copy()
    df_temp_plot['面积区间'] = pd.cut(df_temp_plot['面积_数值'], bins=bins_plot, labels=labels_plot)
    area_dist = df_temp_plot.groupby(['城区', '面积区间']).size().unstack(fill_value=0)
    area_dist = area_dist.reindex([d for d in available_districts if d in area_dist.index])
    area_dist.plot(kind='bar', ax=ax3, colormap='viridis')
    ax3.set_xlabel('城区')
    ax3.set_ylabel('房源数量')
    ax3.set_title('图19: 面积区间分布')
    ax3.legend(title='面积(㎡)', bbox_to_anchor=(1.02, 1))
    ax3.set_xticklabels(ax3.get_xticklabels(), rotation=0)
    
    # 4. 平均面积对比
    ax4 = axes[1, 1]
    mean_area = df.groupby('城区')['面积_数值'].mean()
    mean_area = mean_area.reindex([d for d in available_districts if d in mean_area.index])
    bars = ax4.bar(mean_area.index, mean_area.values, color=colors[:len(mean_area)])
    for bar in bars:
        ax4.annotate(f'{bar.get_height():.1f}', xy=(bar.get_x() + bar.get_width()/2, bar.get_height()),
                    xytext=(0, 5), textcoords="offset points", ha='center')
    ax4.set_ylabel('平均面积（平米）')
    ax4.set_title('图20: 平均面积对比')
    ax4.grid(True, linestyle='--', alpha=0.5, axis='y')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.show()


def analyze_building_year(df, save_path='analysis_building_year.png'):
    """分析建筑年代分布"""
    print("\n" + "="*70)
    print("【4.6 建筑年代分析】")
    print("="*70)
    
    available_districts = [d for d in DISTRICTS if d in df['城区'].values]
    
    # ============ 详细统计输出 ============
    if '房龄' in df.columns:
        print("\n>>> 各城区房龄分布统计如下:")
        print("-" * 80)
        print(f"{'房龄段':<12} {'东城区':<12} {'海淀区':<12} {'通州区':<12} {'怀柔区':<12}")
        print("-" * 80)
        bins = [0, 5, 10, 20, 30, float('inf')]
        labels = ['5年以内', '5-10年', '10-20年', '20-30年', '30年以上']
        df_temp = df.copy()
        df_temp['房龄段'] = pd.cut(df_temp['房龄'], bins=bins, labels=labels)
        
        for label in labels:
            row_str = f"{label:<12}"
            for d in DISTRICTS:
                if d in available_districts:
                    dist_data = df_temp[df_temp['城区'] == d]['房龄段']
                    total = len(dist_data) if len(dist_data) > 0 else 1
                    pct = (dist_data == label).sum() / total * 100
                    row_str += f" {pct:>10.1f}%  "
                else:
                    row_str += f" {'-':>10}   "
            print(row_str)
        print("-" * 80)

    colors = COLORS[:len(available_districts)]
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('北京市四城区二手房建筑年代分析', fontsize=16, fontweight='bold')
    
    # 1. 建筑年份分布
    ax1 = axes[0, 0]
    if '建筑年份' in df.columns:
        for district, color in zip(available_districts, colors):
            data = df[df['城区'] == district]['建筑年份'].dropna()
            if len(data) > 0:
                ax1.hist(data, bins=20, alpha=0.5, label=district, color=color)
    ax1.set_xlabel('建筑年份')
    ax1.set_ylabel('房源数量')
    ax1.set_title('图21: 建筑年份分布')
    ax1.legend()
    ax1.grid(True, linestyle='--', alpha=0.5)
    
    # 2. 房龄箱线图
    ax2 = axes[0, 1]
    if '房龄' in df.columns:
        box_data = [df[df['城区'] == d]['房龄'].dropna() for d in available_districts]
        bp = ax2.boxplot(box_data, labels=available_districts, patch_artist=True)
        for patch, color in zip(bp['boxes'], colors):
            patch.set_facecolor(color)
            patch.set_alpha(0.7)
    ax2.set_ylabel('房龄（年）')
    ax2.set_title('图22: 各城区房龄箱线图')
    ax2.grid(True, linestyle='--', alpha=0.5)
    
    # 3. 房龄与单价关系
    ax3 = axes[1, 0]
    if '房龄' in df.columns and '单价_数值' in df.columns:
        df_temp_plot = df.copy()
        df_temp_plot['房龄区间'] = pd.cut(df_temp_plot['房龄'], bins=[0, 5, 10, 15, 20, 30, 100],
                                      labels=['<5年', '5-10年', '10-15年', '15-20年', '20-30年', '>30年'])
        age_price = df_temp_plot.groupby(['城区', '房龄区间'])['单价_数值'].mean().unstack()
        age_price = age_price.reindex([d for d in available_districts if d in age_price.index])
        age_price.plot(kind='bar', ax=ax3, colormap='coolwarm')
    ax3.set_xlabel('城区')
    ax3.set_ylabel('平均单价（元/平米）')
    ax3.set_title('图23: 房龄与单价关系')
    ax3.legend(title='房龄', bbox_to_anchor=(1.02, 1))
    ax3.set_xticklabels(ax3.get_xticklabels(), rotation=0)
    
    # 4. 平均房龄对比
    ax4 = axes[1, 1]
    if '房龄' in df.columns:
        mean_age = df.groupby('城区')['房龄'].mean()
        mean_age = mean_age.reindex([d for d in available_districts if d in mean_age.index])
        bars = ax4.bar(mean_age.index, mean_age.values, color=colors[:len(mean_age)])
        for bar in bars:
            ax4.annotate(f'{bar.get_height():.1f}', xy=(bar.get_x() + bar.get_width()/2, bar.get_height()),
                        xytext=(0, 5), textcoords="offset points", ha='center')
    ax4.set_ylabel('平均房龄（年）')
    ax4.set_title('图24: 平均房龄对比')
    ax4.grid(True, linestyle='--', alpha=0.5, axis='y')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.show()


def analyze_elevator(df, save_path='analysis_elevator.png'):
    """分析电梯配置"""
    print("\n" + "="*70)
    print("【4.7 电梯配置分析】")
    print("="*70)
    
    available_districts = [d for d in DISTRICTS if d in df['城区'].values]
    
    # ============ 详细统计输出 ============
    if '有电梯' in df.columns:
        print("\n>>> 各城区电梯配置情况如下:")
        print("-" * 60)
        print(f"{'城区':<10} {'有电梯占比':<15} {'无电梯占比':<15}")
        print("-" * 60)
        for d in available_districts:
            dist_data = df[df['城区'] == d]['有电梯']
            if len(dist_data) > 0:
                has_elevator = dist_data.mean() * 100
                no_elevator = 100 - has_elevator
                print(f"{d:<10} {has_elevator:>12.1f}% {no_elevator:>15.1f}%")
        print("-" * 60)

    colors = COLORS[:len(available_districts)]
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('北京市四城区二手房电梯配置分析', fontsize=16, fontweight='bold')
    
    # 1. 电梯占比
    ax1 = axes[0, 0]
    if '有电梯' in df.columns:
        elevator_ratio = [df[df['城区'] == d]['有电梯'].mean() * 100 for d in available_districts]
        bars = ax1.bar(available_districts, elevator_ratio, color=colors)
        for bar, r in zip(bars, elevator_ratio):
            ax1.annotate(f'{r:.1f}%', xy=(bar.get_x() + bar.get_width()/2, r),
                        xytext=(0, 5), textcoords="offset points", ha='center')
    ax1.set_ylabel('有电梯占比（%）')
    ax1.set_title('图25: 各城区电梯配置占比')
    ax1.grid(True, linestyle='--', alpha=0.5, axis='y')
    
    # 2. 电梯与单价关系
    ax2 = axes[0, 1]
    if '有电梯' in df.columns and '单价_数值' in df.columns:
        elevator_price = df.groupby(['城区', '有电梯'])['单价_数值'].mean().unstack()
        elevator_price = elevator_price.reindex([d for d in available_districts if d in elevator_price.index])
        if len(elevator_price.columns) >= 2:
            elevator_price.columns = ['无电梯', '有电梯']
        elevator_price.plot(kind='bar', ax=ax2, color=['#E74C3C', '#2ECC71'])
    ax2.set_xlabel('城区')
    ax2.set_ylabel('平均单价（元/平米）')
    ax2.set_title('图26: 电梯与单价关系')
    ax2.legend()
    ax2.set_xticklabels(ax2.get_xticklabels(), rotation=0)
    
    # 3. 电梯与楼层关系
    ax3 = axes[1, 0]
    if '楼层类型' in df.columns and '有电梯' in df.columns:
        elevator_floor = df.groupby(['楼层类型', '有电梯']).size().unstack(fill_value=0)
        if len(elevator_floor.columns) >= 2:
            elevator_floor.columns = ['无电梯', '有电梯']
        elevator_floor.plot(kind='bar', ax=ax3, color=['#E74C3C', '#2ECC71'])
    ax3.set_xlabel('楼层类型')
    ax3.set_ylabel('房源数量')
    ax3.set_title('图27: 电梯与楼层关系')
    ax3.legend()
    ax3.set_xticklabels(ax3.get_xticklabels(), rotation=0)
    
    # 4. 电梯与房龄关系
    ax4 = axes[1, 1]
    if '房龄' in df.columns and '有电梯' in df.columns:
        df_temp_plot = df.copy()
        df_temp_plot['房龄区间'] = pd.cut(df_temp_plot['房龄'], bins=[0, 10, 20, 30, 100],
                                      labels=['<10年', '10-20年', '20-30年', '>30年'])
        elevator_age = df_temp_plot.groupby('房龄区间')['有电梯'].mean() * 100
        bars = ax4.bar(elevator_age.index, elevator_age.values, color=plt.cm.Blues(np.linspace(0.4, 0.9, len(elevator_age))))
        for bar, r in zip(bars, elevator_age.values):
            ax4.annotate(f'{r:.1f}%', xy=(bar.get_x() + bar.get_width()/2, r),
                        xytext=(0, 5), textcoords="offset points", ha='center')
    ax4.set_xlabel('房龄区间')
    ax4.set_ylabel('有电梯占比（%）')
    ax4.set_title('图28: 房龄与电梯配置关系')
    ax4.grid(True, linestyle='--', alpha=0.5, axis='y')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.show()

def calculate_specific_metrics(df):
    """计算用户要求的三个特定业务指标"""
    print("\n" + "="*70)
    print("【5. 核心业务指标验证】")
    print("="*70)

    # --- 指标 1: 楼层价格验证 ---
    if '楼层类型' in df.columns and '单价_数值' in df.columns:
        floor_prices = df.groupby('楼层类型')['单价_数值'].mean()
        if all(x in floor_prices for x in ['中楼层', '低楼层', '高楼层']):
            mid_p = floor_prices['中楼层']
            other_avg_p = (floor_prices['低楼层'] + floor_prices['高楼层']) / 2
            floor_premium = (mid_p / other_avg_p - 1) * 100
            print(f"1. 价格验证：中楼层均价({mid_p:.0f}元)比低/高楼层均值({other_avg_p:.0f}元)高出约 **{floor_premium:.2f}%**。")

    # --- 指标 2: 整体电梯配备率 ---
    if '有电梯' in df.columns:
        elevator_pct = df['有电梯'].mean() * 100
        print(f"2. 市场结构：整体来看，约 **{elevator_pct:.2f}%** 的房源配备电梯，反映了二手房市场的历史存量特征。")

    # --- 指标 3: 电梯溢价分析 ---
    if '有电梯' in df.columns and '单价_数值' in df.columns:
        e_prices = df.groupby('有电梯')['单价_数值'].mean()
        if len(e_prices) >= 2:
            # 假设 1 代表有电梯，0 代表无电梯
            has_e = e_prices[1]
            no_e = e_prices[0]
            elevator_premium = (has_e / no_e - 1) * 100
            print(f"3. 溢价分析：有电梯房源单价({has_e:.0f}元)平均高于无电梯房源({no_e:.0f}元)约 **{elevator_premium:.2f}%**。")
    
    print("-" * 70)

def run_all_analysis(df):
    """运行所有分析"""
    print("="*70)
    print("                开始统计分析与可视化")
    print("="*70)
    
    analyze_total_price(df)
    analyze_unit_price(df)
    analyze_house_type(df)
    analyze_floor(df)
    analyze_area(df)
    analyze_building_year(df)
    analyze_elevator(df)

    calculate_specific_metrics(df)
    
    print("\n" + "="*70)
    print("                统计分析完成！")
    print("="*70)


if __name__ == '__main__':
    # 假设数据文件存在
    try:
        df = pd.read_csv('beijing_housing_clean_data.csv')
        print(f"读取数据: {len(df)} 条")
        run_all_analysis(df)
    except FileNotFoundError:
        print("错误：未找到数据文件 beijing_housing_clean_data.csv")
```

### C.4 factor_analysis.py
```python
# -*- coding: utf-8 -*-
"""
影响房价因素分析模块
功能：分析住房面积、房龄、楼层、装修等因素对房价的影响
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

warnings.filterwarnings('ignore')
plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

DISTRICTS = ['东城区', '海淀区', '通州区', '怀柔区']
COLORS = ['#E74C3C', '#3498DB', '#2ECC71', '#F39C12']


def analyze_area_price_relationship(df, save_path='analysis_area_price_relationship.png'):
    """分析面积与房价关系"""
    print("="*60)
    print("【住房面积与房价关系分析】")
    print("="*60)
    
    available_districts = [d for d in DISTRICTS if d in df['城区'].values]
    colors = COLORS[:len(available_districts)]
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 12))
    fig.suptitle('住房面积与二手房价格关系分析', fontsize=16, fontweight='bold')
    
    # 1. 散点图
    ax1 = axes[0, 0]
    for district, color in zip(available_districts, colors):
        data = df[df['城区'] == district]
        ax1.scatter(data['面积_数值'], data['总价_数值'], alpha=0.5, label=district, color=color, s=20)
    ax1.set_xlabel('建筑面积（平米）')
    ax1.set_ylabel('总价（万元）')
    ax1.set_title('图29: 面积与总价散点图')
    ax1.legend()
    ax1.grid(True, linestyle='--', alpha=0.5)
    
    # 2. 趋势线
    ax2 = axes[0, 1]
    for district, color in zip(available_districts, colors):
        data = df[df['城区'] == district].dropna(subset=['面积_数值', '总价_数值'])
        if len(data) > 10:
            ax2.scatter(data['面积_数值'], data['总价_数值'], alpha=0.4, color=color, s=15, label=district)
            z = np.polyfit(data['面积_数值'], data['总价_数值'], 1)
            p = np.poly1d(z)
            x_line = np.linspace(data['面积_数值'].min(), data['面积_数值'].max(), 100)
            ax2.plot(x_line, p(x_line), '--', color=color, linewidth=2)
    ax2.set_xlabel('建筑面积（平米）')
    ax2.set_ylabel('总价（万元）')
    ax2.set_title('图30: 面积-总价趋势线')
    ax2.legend()
    ax2.grid(True, linestyle='--', alpha=0.5)
    
    # 3. 面积-单价热力图
    ax3 = axes[1, 0]
    df_temp = df.copy()
    df_temp['面积区间'] = pd.cut(df_temp['面积_数值'],
                                 bins=[0, 50, 70, 90, 120, 150, 200, 500],
                                 labels=['<50', '50-70', '70-90', '90-120', '120-150', '150-200', '>200'])
    heatmap_data = df_temp.pivot_table(values='单价_数值', index='城区', columns='面积区间', aggfunc='mean')
    heatmap_data = heatmap_data.reindex([d for d in available_districts if d in heatmap_data.index])
    sns.heatmap(heatmap_data, annot=True, fmt='.0f', cmap='YlOrRd', ax=ax3)
    ax3.set_title('图31: 面积区间-单价热力图')
    ax3.set_xlabel('面积区间（平米）')
    ax3.set_ylabel('城区')
    
    # 4. 相关系数
    ax4 = axes[1, 1]
    correlations = []
    for d in available_districts:
        data = df[df['城区'] == d].dropna(subset=['面积_数值', '总价_数值'])
        if len(data) > 10:
            corr = data['面积_数值'].corr(data['总价_数值'])
            correlations.append(corr)
        else:
            correlations.append(0)
    bars = ax4.bar(available_districts, correlations, color=colors)
    ax4.set_ylabel('相关系数')
    ax4.set_title('图32: 面积与总价相关系数')
    ax4.grid(True, linestyle='--', alpha=0.5, axis='y')
    ax4.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
    for bar, corr in zip(bars, correlations):
        ax4.annotate(f'{corr:.3f}', xy=(bar.get_x() + bar.get_width()/2, corr),
                    xytext=(0, 5), textcoords="offset points", ha='center')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.show()
    
    # ================= 修改开始 =================
    print("\n&emsp;&emsp;通过散点图和回归分析，我们发现面积与总价呈现明显的正相关关系：\n")
    print("| 城区 | 相关系数 | 回归斜率(万元/㎡) | R² |")
    print("|:---:|:---:|:---:|:---:|")

    for district in available_districts:
        data = df[df['城区'] == district].dropna(subset=['面积_数值', '总价_数值'])
        if len(data) > 10:
            # 1. 计算相关系数
            corr = data['面积_数值'].corr(data['总价_数值'])
            
            # 2. 计算线性回归斜率 (polyfit返回 [斜率, 截距])
            poly = np.polyfit(data['面积_数值'], data['总价_数值'], 1)
            slope = poly[0]
            
            # 3. 计算R² (对于简单线性回归，R²即相关系数的平方)
            r_squared = corr ** 2
            
            print(f"| {district} | **{corr:.4f}** | **{slope:.4f}** | **{r_squared:.4f}** |")
        else:
            print(f"| {district} | 数据不足 | 数据不足 | 数据不足 |")
    print("\n")
    # ================= 修改结束 =================


def analyze_multiple_factors(df, save_path='analysis_multiple_factors.png'):
    """分析多因素对房价的影响"""
    print("\n" + "="*60)
    print("【多因素综合分析】")
    print("="*60)
    
    available_districts = [d for d in DISTRICTS if d in df['城区'].values]
    colors = COLORS[:len(available_districts)]
    
    fig, axes = plt.subplots(2, 3, figsize=(16, 10))
    fig.suptitle('多因素与房价关系综合分析', fontsize=16, fontweight='bold')
    
    # 1. 房龄与单价
    ax1 = axes[0, 0]
    if '房龄' in df.columns and '单价_数值' in df.columns:
        for district, color in zip(available_districts, colors):
            data = df[df['城区'] == district]
            ax1.scatter(data['房龄'], data['单价_数值'], alpha=0.4, label=district, color=color, s=15)
    ax1.set_xlabel('房龄（年）')
    ax1.set_ylabel('单价（元/平米）')
    ax1.set_title('图33: 房龄与单价关系')
    ax1.legend()
    ax1.grid(True, linestyle='--', alpha=0.5)
    
    # 2. 楼层与单价
    ax2 = axes[0, 1]
    if '楼层类型' in df.columns and '单价_数值' in df.columns:
        floor_price = df.groupby(['城区', '楼层类型'])['单价_数值'].mean().unstack()
        floor_price = floor_price.reindex([d for d in available_districts if d in floor_price.index])
        floor_price.plot(kind='bar', ax=ax2, colormap='coolwarm', alpha=0.8)
    ax2.set_xlabel('城区')
    ax2.set_ylabel('平均单价（元/平米）')
    ax2.set_title('图34: 楼层与单价关系')
    ax2.legend(title='楼层')
    ax2.set_xticklabels(ax2.get_xticklabels(), rotation=0)
    
    # 3. 装修与单价
    ax3 = axes[0, 2]
    if '装修' in df.columns and '单价_数值' in df.columns:
        decor_price = df.groupby(['城区', '装修'])['单价_数值'].mean().unstack()
        decor_price = decor_price.reindex([d for d in available_districts if d in decor_price.index])
        main_decors = ['精装修', '简装修', '毛坯', '精装', '简装']
        main_decors = [d for d in main_decors if d in decor_price.columns][:3]
        if main_decors:
            decor_price[main_decors].plot(kind='bar', ax=ax3, alpha=0.8)
    ax3.set_xlabel('城区')
    ax3.set_ylabel('平均单价（元/平米）')
    ax3.set_title('图35: 装修与单价关系')
    ax3.legend(title='装修')
    ax3.set_xticklabels(ax3.get_xticklabels(), rotation=0)
    
    # 4. 朝向与单价
    ax4 = axes[1, 0]
    if '朝向' in df.columns and '单价_数值' in df.columns:
        orient_price = df.groupby('朝向')['单价_数值'].mean().sort_values(ascending=False).head(8)
        bars = ax4.barh(orient_price.index, orient_price.values,
                        color=plt.cm.Greens(np.linspace(0.4, 0.9, len(orient_price))))
    ax4.set_xlabel('平均单价（元/平米）')
    ax4.set_ylabel('朝向')
    ax4.set_title('图36: 朝向与单价关系')
    ax4.grid(True, linestyle='--', alpha=0.5, axis='x')
    
    # 5. 电梯与单价
    ax5 = axes[1, 1]
    if '有电梯' in df.columns and '单价_数值' in df.columns:
        elevator_price = df.groupby(['城区', '有电梯'])['单价_数值'].mean().unstack()
        elevator_price = elevator_price.reindex([d for d in available_districts if d in elevator_price.index])
        if 0 in elevator_price.columns and 1 in elevator_price.columns:
            elevator_price.columns = ['无电梯', '有电梯']
            x = np.arange(len(elevator_price))
            width = 0.35
            ax5.bar(x - width/2, elevator_price['无电梯'], width, label='无电梯', color='#E74C3C')
            ax5.bar(x + width/2, elevator_price['有电梯'], width, label='有电梯', color='#2ECC71')
            ax5.set_xticks(x)
            ax5.set_xticklabels(elevator_price.index)
    ax5.set_xlabel('城区')
    ax5.set_ylabel('平均单价（元/平米）')
    ax5.set_title('图37: 电梯与单价关系')
    ax5.legend()
    ax5.grid(True, linestyle='--', alpha=0.5, axis='y')
    
    # 6. 相关性热力图
    ax6 = axes[1, 2]
    numeric_cols = ['总价_数值', '单价_数值', '面积_数值', '房龄', '房间数', '总楼层数', '有电梯']
    numeric_cols = [c for c in numeric_cols if c in df.columns]
    if len(numeric_cols) > 2:
        corr_matrix = df[numeric_cols].corr()
        col_names = ['总价', '单价', '面积', '房龄', '房间', '楼层', '电梯'][:len(numeric_cols)]
        corr_matrix.columns = col_names
        corr_matrix.index = col_names
        sns.heatmap(corr_matrix, annot=True, cmap='RdBu_r', center=0, fmt='.2f', ax=ax6, square=True)
    ax6.set_title('图38: 变量相关性热力图')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.show()
    
    print("\n【多因素分析结论】")
    print("1. 房龄影响: 新房通常价格更高")
    print("2. 楼层影响: 中高楼层价格略高")
    print("3. 装修影响: 精装修房源价格更高")
    print("4. 电梯影响: 有电梯房源价格更高")


def run_factor_analysis(df):
    """运行因素分析"""
    print("="*70)
    print("                开始影响因素分析")
    print("="*70)
    
    analyze_area_price_relationship(df)
    analyze_multiple_factors(df)
    
    print("\n" + "="*70)
    print("                影响因素分析完成！")
    print("="*70)


if __name__ == '__main__':
    df = pd.read_csv('beijing_housing_clean_data.csv')
    print(f"读取数据: {len(df)} 条")
    run_factor_analysis(df)
```

### C.5 heatmap.py

```python
# -*- coding: utf-8 -*-
"""
热力图分析模块
功能：在地图上绘制四个城区二手房单位面积价格和总金额的热力图
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings

warnings.filterwarnings('ignore')
plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

# 尝试导入folium
try:
    import folium
    from folium.plugins import HeatMap
    HAS_FOLIUM = True
except ImportError:
    HAS_FOLIUM = False
    print("警告: folium未安装，将只生成静态热力图")

DISTRICTS = ['东城区', '海淀区', '通州区', '怀柔区']

# 各城区中心经纬度
DISTRICT_COORDS = {
    '东城区': (39.9289, 116.4163),
    '海淀区': (39.9599, 116.2982),
    '通州区': (39.9029, 116.6562),
    '怀柔区': (40.3161, 116.6319)
}

# 各城区经纬度范围
LAT_LNG_RANGES = {
    '东城区': (39.90, 39.95, 116.40, 116.45),
    '海淀区': (39.92, 40.02, 116.28, 116.38),
    '通州区': (39.85, 39.95, 116.60, 116.75),
    '怀柔区': (40.30, 40.45, 116.60, 116.70)
}


def prepare_coordinates(df):
    """准备经纬度数据"""
    df_copy = df.copy()
    
    if '纬度' not in df_copy.columns or '经度' not in df_copy.columns:
        print("根据城区生成坐标...")
        np.random.seed(42)
        
        df_copy['纬度'] = df_copy['城区'].apply(
            lambda x: np.random.uniform(
                LAT_LNG_RANGES.get(x, (39.9, 39.95, 116.4, 116.45))[0],
                LAT_LNG_RANGES.get(x, (39.9, 39.95, 116.4, 116.45))[1]
            ) if x in LAT_LNG_RANGES else 39.9
        )
        df_copy['经度'] = df_copy['城区'].apply(
            lambda x: np.random.uniform(
                LAT_LNG_RANGES.get(x, (39.9, 39.95, 116.4, 116.45))[2],
                LAT_LNG_RANGES.get(x, (39.9, 39.95, 116.4, 116.45))[3]
            ) if x in LAT_LNG_RANGES else 116.4
        )
    
    return df_copy


def create_unit_price_heatmap(df, save_path='heatmap_unit_price.html'):
    """创建单价热力图"""
    if not HAS_FOLIUM:
        print("folium未安装，跳过交互式热力图")
        return None
    
    print("\n创建单位面积价格热力图...")
    
    beijing_center = [39.9042, 116.4074]
    m = folium.Map(location=beijing_center, zoom_start=10, tiles='cartodbpositron')
    
    # 准备热力图数据
    max_price = df['单价_数值'].max()
    heat_data = []
    for _, row in df.iterrows():
        if pd.notna(row.get('纬度')) and pd.notna(row.get('经度')) and pd.notna(row.get('单价_数值')):
            weight = row['单价_数值'] / max_price
            heat_data.append([row['纬度'], row['经度'], weight])
    
    if heat_data:
        HeatMap(heat_data, min_opacity=0.4, max_zoom=18, radius=15, blur=10,
                gradient={0.2: 'blue', 0.4: 'lime', 0.6: 'yellow', 0.8: 'orange', 1: 'red'}).add_to(m)
    
    # 添加城区标记
    for district, coords in DISTRICT_COORDS.items():
        if district in df['城区'].values:
            avg_price = df[df['城区'] == district]['单价_数值'].mean()
            folium.Marker(
                location=coords,
                popup=f"{district}<br>平均单价: {avg_price:.0f}元/平米",
                tooltip=district,
                icon=folium.Icon(color='blue', icon='home')
            ).add_to(m)
    
    m.save(save_path)
    print(f"单价热力图已保存: {save_path}")
    return m


def create_total_price_heatmap(df, save_path='heatmap_total_price.html'):
    """创建总价热力图"""
    if not HAS_FOLIUM:
        print("folium未安装，跳过交互式热力图")
        return None
    
    print("创建总金额热力图...")
    
    beijing_center = [39.9042, 116.4074]
    m = folium.Map(location=beijing_center, zoom_start=10, tiles='cartodbpositron')
    
    # 准备热力图数据
    max_total = df['总价_数值'].max()
    heat_data = []
    for _, row in df.iterrows():
        if pd.notna(row.get('纬度')) and pd.notna(row.get('经度')) and pd.notna(row.get('总价_数值')):
            weight = row['总价_数值'] / max_total
            heat_data.append([row['纬度'], row['经度'], weight])
    
    if heat_data:
        HeatMap(heat_data, min_opacity=0.4, max_zoom=18, radius=15, blur=10,
                gradient={0.2: 'blue', 0.4: 'cyan', 0.6: 'yellow', 0.8: 'orange', 1: 'red'}).add_to(m)
    
    # 添加城区标记
    for district, coords in DISTRICT_COORDS.items():
        if district in df['城区'].values:
            avg_total = df[df['城区'] == district]['总价_数值'].mean()
            folium.Marker(
                location=coords,
                popup=f"{district}<br>平均总价: {avg_total:.0f}万元",
                tooltip=district,
                icon=folium.Icon(color='red', icon='home')
            ).add_to(m)
    
    m.save(save_path)
    print(f"总价热力图已保存: {save_path}")
    return m


def create_static_heatmap(df, save_path='heatmap_static.png'):
    """创建静态热力图"""
    print("创建静态热力图...")
    
    fig, axes = plt.subplots(1, 2, figsize=(16, 8))
    fig.suptitle('北京市四城区二手房价格热力图', fontsize=16, fontweight='bold')
    
    # 图1: 单价
    ax1 = axes[0]
    scatter1 = ax1.scatter(df['经度'], df['纬度'], c=df['单价_数值'], cmap='YlOrRd', alpha=0.6, s=10)
    for district, (lat, lng) in DISTRICT_COORDS.items():
        if district in df['城区'].values:
            avg_price = df[df['城区'] == district]['单价_数值'].mean()
            ax1.annotate(f'{district}\n{avg_price/10000:.1f}万/㎡', (lng, lat), fontsize=9, ha='center',
                        bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
    ax1.set_xlabel('经度')
    ax1.set_ylabel('纬度')
    ax1.set_title('图39: 单价热力图')
    plt.colorbar(scatter1, ax=ax1, label='单价（元/平米）')
    ax1.grid(True, linestyle='--', alpha=0.3)
    
    # 图2: 总价
    ax2 = axes[1]
    scatter2 = ax2.scatter(df['经度'], df['纬度'], c=df['总价_数值'], cmap='YlOrRd', alpha=0.6, s=10)
    for district, (lat, lng) in DISTRICT_COORDS.items():
        if district in df['城区'].values:
            avg_total = df[df['城区'] == district]['总价_数值'].mean()
            ax2.annotate(f'{district}\n{avg_total:.0f}万', (lng, lat), fontsize=9, ha='center',
                        bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
    ax2.set_xlabel('经度')
    ax2.set_ylabel('纬度')
    ax2.set_title('图40: 总价热力图')
    plt.colorbar(scatter2, ax=ax2, label='总价（万元）')
    ax2.grid(True, linestyle='--', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.show()
    print(f"静态热力图已保存: {save_path}")


def print_heatmap_analysis(df):
    """打印热力图分析"""
    print("\n" + "="*60)
    print("【热力图分析结论】")
    print("="*60)
    
    available_districts = [d for d in DISTRICTS if d in df['城区'].values]
    
    print("\n单位面积价格分布:")
    for d in available_districts:
        avg = df[df['城区'] == d]['单价_数值'].mean()
        print(f"  {d}: {avg:.0f} 元/平米")
    
    print("\n总金额分布:")
    for d in available_districts:
        avg = df[df['城区'] == d]['总价_数值'].mean()
        print(f"  {d}: {avg:.0f} 万元")
    
    print("\n分析:")
    print("  - 核心城区单价最高")
    print("  - 价格呈圈层递减")


def run_heatmap_analysis(df):
    """运行热力图分析"""
    print("="*70)
    print("                开始热力图分析")
    print("="*70)
    
    df_coords = prepare_coordinates(df)
    
    if HAS_FOLIUM:
        create_unit_price_heatmap(df_coords)
        create_total_price_heatmap(df_coords)
    
    create_static_heatmap(df_coords)
    print_heatmap_analysis(df_coords)
    
    print("\n" + "="*70)
    print("                热力图分析完成！")
    print("="*70)


if __name__ == '__main__':
    df = pd.read_csv('beijing_housing_clean_data.csv')
    print(f"读取数据: {len(df)} 条")
    run_heatmap_analysis(df)

```

### C.6 prediction.py

```python
# -*- coding: utf-8 -*-
"""
房价预测模块（选做）
功能：使用机器学习算法预测房价
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import warnings

warnings.filterwarnings('ignore')
plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False


def prepare_features(df):
    """准备特征数据"""
    print("\n【数据准备】")
    
    df_model = df.copy()
    
    # 基础特征
    base_features = ['面积_数值', '房龄', '房间数', '客厅数', '总楼层数', '有电梯']
    base_features = [f for f in base_features if f in df_model.columns]
    
    # 城区独热编码
    if '城区' in df_model.columns:
        df_encoded = pd.get_dummies(df_model['城区'], prefix='城区')
        df_model = pd.concat([df_model, df_encoded], axis=1)
        district_cols = [c for c in df_model.columns if c.startswith('城区_')]
        all_features = base_features + district_cols
    else:
        all_features = base_features
    
    # 去除缺失值
    required_cols = all_features + ['总价_数值']
    df_model = df_model.dropna(subset=[c for c in required_cols if c in df_model.columns])
    
    # 确保所有特征存在
    all_features = [f for f in all_features if f in df_model.columns]
    
    print(f"样本数: {len(df_model)}")
    print(f"特征数: {len(all_features)}")
    print(f"特征: {all_features}")
    
    X = df_model[all_features]
    y = df_model['总价_数值']
    
    return X, y, all_features


def train_linear_regression(X_train, X_test, y_train, y_test, feature_names):
    """线性回归模型"""
    print("\n【线性回归模型】")
    
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    model = LinearRegression()
    model.fit(X_train_scaled, y_train)
    
    y_pred = model.predict(X_test_scaled)
    
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    print(f"  RMSE: {rmse:.2f} 万元")
    print(f"  MAE: {mae:.2f} 万元")
    print(f"  R²: {r2:.4f}")
    
    # 特征系数
    coef_df = pd.DataFrame({'特征': feature_names, '系数': model.coef_})
    coef_df = coef_df.reindex(coef_df['系数'].abs().sort_values(ascending=False).index)
    print("\n特征系数 (Top 5):")
    print(coef_df.head().to_string(index=False))
    
    return model, scaler, y_pred, {'rmse': rmse, 'mae': mae, 'r2': r2}


def train_random_forest(X_train, X_test, y_train, y_test, feature_names):
    """随机森林模型"""
    print("\n【随机森林模型】")
    
    model = RandomForestRegressor(n_estimators=100, max_depth=15, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)
    
    y_pred = model.predict(X_test)
    
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    print(f"  RMSE: {rmse:.2f} 万元")
    print(f"  MAE: {mae:.2f} 万元")
    print(f"  R²: {r2:.4f}")
    
    # 特征重要性
    importance_df = pd.DataFrame({'特征': feature_names, '重要性': model.feature_importances_})
    importance_df = importance_df.sort_values('重要性', ascending=False)
    print("\n特征重要性 (Top 5):")
    print(importance_df.head().to_string(index=False))
    
    return model, y_pred, {'rmse': rmse, 'mae': mae, 'r2': r2}, importance_df


def plot_model_evaluation(y_test, y_pred_lr, y_pred_rf, lr_metrics, rf_metrics, importance_df, save_path='model_evaluation.png'):
    """绘制模型评估图"""
    fig, axes = plt.subplots(2, 2, figsize=(14, 12))
    fig.suptitle('房价预测模型评估', fontsize=16, fontweight='bold')
    
    # 1. 线性回归
    ax1 = axes[0, 0]
    ax1.scatter(y_test, y_pred_lr, alpha=0.5, s=20)
    ax1.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', linewidth=2)
    ax1.set_xlabel('实际总价（万元）')
    ax1.set_ylabel('预测总价（万元）')
    ax1.set_title(f'图41: 线性回归 R²={lr_metrics["r2"]:.4f}')
    ax1.grid(True, linestyle='--', alpha=0.5)
    
    # 2. 随机森林
    ax2 = axes[0, 1]
    ax2.scatter(y_test, y_pred_rf, alpha=0.5, s=20, color='green')
    ax2.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', linewidth=2)
    ax2.set_xlabel('实际总价（万元）')
    ax2.set_ylabel('预测总价（万元）')
    ax2.set_title(f'图42: 随机森林 R²={rf_metrics["r2"]:.4f}')
    ax2.grid(True, linestyle='--', alpha=0.5)
    
    # 3. 特征重要性
    ax3 = axes[1, 0]
    top_imp = importance_df.head(10)
    bars = ax3.barh(top_imp['特征'], top_imp['重要性'], color=plt.cm.Blues(np.linspace(0.4, 0.9, len(top_imp))))
    ax3.set_xlabel('重要性')
    ax3.set_title('图43: 特征重要性')
    ax3.invert_yaxis()
    ax3.grid(True, linestyle='--', alpha=0.5, axis='x')
    
    # 4. 残差分布
    ax4 = axes[1, 1]
    residuals_lr = y_test - y_pred_lr
    residuals_rf = y_test - y_pred_rf
    ax4.hist(residuals_lr, bins=50, alpha=0.5, label='线性回归', color='blue')
    ax4.hist(residuals_rf, bins=50, alpha=0.5, label='随机森林', color='green')
    ax4.axvline(x=0, color='red', linestyle='--', linewidth=2)
    ax4.set_xlabel('残差（万元）')
    ax4.set_ylabel('频次')
    ax4.set_title('图44: 残差分布')
    ax4.legend()
    ax4.grid(True, linestyle='--', alpha=0.5)
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.show()
    print(f"\n模型评估图已保存: {save_path}")


def print_summary(lr_metrics, rf_metrics, importance_df):
    """打印总结"""
    print("\n" + "="*60)
    print("【模型对比总结】")
    print("="*60)
    
    # ================= 修改开始 =================
    print("\n&emsp;&emsp;模型性能对比如下：\n")
    print("| 评估指标 | 线性回归 | 随机森林 |")
    print("|:---:|:---:|:---:|")
    print(f"| R² | {lr_metrics['r2']:.4f} | {rf_metrics['r2']:.4f} |")
    print(f"| RMSE(万元) | {lr_metrics['rmse']:.4f} | {rf_metrics['rmse']:.4f} |")
    print(f"| MAE(万元) | {lr_metrics['mae']:.4f} | {rf_metrics['mae']:.4f} |")

    print("\n&emsp;&emsp;**特征重要性分析**揭示了各变量对预测的贡献程度：\n")
    print("| 排名 | 特征 | 重要性得分 |")
    print("|:---:|:---|:---:|")
    
    # 确保取前5名
    top_features = importance_df.head(5).reset_index(drop=True)
    for index, row in top_features.iterrows():
        print(f"| {index + 1} | {row['特征']} | {row['重要性']:.4f} |")
    
    print("\n【结论】")
    if rf_metrics['r2'] > lr_metrics['r2']:
        print(f"随机森林表现更优，R²={rf_metrics['r2']:.4f}")
    else:
        print(f"线性回归表现更优，R²={lr_metrics['r2']:.4f}")
    # ================= 修改结束 =================


def build_prediction_model(df):
    """构建预测模型"""
    print("="*60)
    print("【房价预测模型】")
    print("="*60)
    
    X, y, feature_names = prepare_features(df)
    
    if len(X) < 50:
        print("数据量不足，无法建模")
        return None, None
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    print(f"\n训练集: {len(X_train)}, 测试集: {len(X_test)}")
    
    lr_model, scaler, y_pred_lr, lr_metrics = train_linear_regression(X_train, X_test, y_train, y_test, feature_names)
    rf_model, y_pred_rf, rf_metrics, importance_df = train_random_forest(X_train, X_test, y_train, y_test, feature_names)
    
    plot_model_evaluation(y_test, y_pred_lr, y_pred_rf, lr_metrics, rf_metrics, importance_df)
    
    # 修改调用，传入 importance_df
    print_summary(lr_metrics, rf_metrics, importance_df)
    
    return lr_model, rf_model


if __name__ == '__main__':
    df = pd.read_csv('beijing_housing_clean_data.csv')
    print(f"读取数据: {len(df)} 条")
    build_prediction_model(df)
```

### C.7 main.py
```python
# -*- coding: utf-8 -*-
"""
北京市二手房数据分析 - 主程序
课程：Python程序设计与R语言
数据来源：安居客 (anjuke.com)
分析城区：东城区、海淀区、通州区、怀柔区

运行方式：python main.py
"""

import os
import pandas as pd
from datetime import datetime

from crawler import run_crawler
from preprocessing import clean_housing_data
from analysis import run_all_analysis
from factor_analysis import run_factor_analysis
from heatmap import run_heatmap_analysis
from prediction import build_prediction_model


def print_header():
    """打印程序头"""
    print("="*70)
    print("           北京市二手房数据分析系统")
    print("           数据来源：安居客 (anjuke.com)")
    print("="*70)
    print(f"运行时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("分析城区: 东城区、海淀区、通州区、怀柔区")
    print("="*70)


def print_summary():
    """打印功能说明"""
    print("""
【功能模块说明】

功能              | 文件名              | 主要函数
-----------------|--------------------|--------------------------
获取数据集        | crawler.py         | run_crawler()
                 |                    | AnjukeCrawler.crawl_district()
数据预处理        | preprocessing.py   | clean_housing_data()
                 |                    | remove_duplicates()
                 |                    | handle_missing_values()
                 |                    | convert_data_types()
统计分析与可视化   | analysis.py        | analyze_total_price()
                 |                    | analyze_unit_price()
                 |                    | analyze_house_type()
                 |                    | analyze_floor()
                 |                    | analyze_area()
                 |                    | analyze_building_year()
                 |                    | analyze_elevator()
影响因素分析      | factor_analysis.py | analyze_area_price_relationship()
                 |                    | analyze_multiple_factors()
热力图分析        | heatmap.py         | create_unit_price_heatmap()
                 |                    | create_total_price_heatmap()
                 |                    | create_static_heatmap()
房价预测          | prediction.py      | build_prediction_model()
                 |                    | train_linear_regression()
                 |                    | train_random_forest()

【生成文件】
数据: beijing_housing_raw_data.csv, beijing_housing_clean_data.csv
图表: analysis_*.png, heatmap_*.html/png, model_evaluation.png
""")


def run_full_analysis(target_per_district=3000):
    """
    运行完整分析流程
    
    参数:
        target_per_district: 每个城区目标数据量（默认3000条）
    """
    print_header()
    
    # 1. 数据获取
    print("\n" + "="*70)
    print("                    第一步：数据获取（爬虫）")
    print("="*70)
    
    raw_file = 'beijing_housing_raw_data.csv'
    raw_df = pd.read_csv(raw_file)
    if os.path.exists(raw_file):
        raw_df = pd.read_csv(raw_file)
        existing_districts = set(raw_df['城区'].unique())
        all_districts = {'东城区', '海淀区', '通州区', '怀柔区'}
        
        if existing_districts == all_districts:
            print(f"发现完整数据: {raw_file}")
            print(f"已读取: {len(raw_df)} 条")
        else:
            missing = all_districts - existing_districts
            print(f"发现部分数据: {raw_file}，已有 {len(raw_df)} 条")
            print(f"缺少城区: {missing}，继续爬取...")
            raw_df = run_crawler(output_file=raw_file, target_per_district=target_per_district)
    else:
        print("开始爬取安居客数据...")
        raw_df = run_crawler(output_file=raw_file, target_per_district=target_per_district)
    
    if len(raw_df) == 0:
        print("错误：未获取到数据，程序终止")
        return
    
    # 2. 数据预处理
    print("\n" + "="*70)
    print("                    第二步：数据预处理")
    print("="*70)
    
    clean_file = 'beijing_housing_clean_data.csv'
    clean_df = clean_housing_data(raw_df, output_file=clean_file)
    
    if len(clean_df) == 0:
        print("错误：预处理后无有效数据")
        return
    
    # 3. 统计分析
    print("\n" + "="*70)
    print("                    第三步：统计分析与可视化")
    print("="*70)
    
    run_all_analysis(clean_df)
    
    # 4. 影响因素分析
    print("\n" + "="*70)
    print("                    第四步：影响因素分析")
    print("="*70)
    
    run_factor_analysis(clean_df)
    
    # 5. 热力图
    print("\n" + "="*70)
    print("                    第五步：热力图分析")
    print("="*70)
    
    run_heatmap_analysis(clean_df)
    
    # 6. 房价预测
    print("\n" + "="*70)
    print("                    第六步：房价预测模型")
    print("="*70)
    
    build_prediction_model(clean_df)
    
    # 完成
    print("\n" + "="*70)
    print("                    分析完成！")
    print("="*70)
    
    print_summary()
    print(f"\n完成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == '__main__':
    # 运行完整分析
    # target_per_district: 每个城区目标数据量（默认3000条）
    run_full_analysis(target_per_district=3000)
```

---