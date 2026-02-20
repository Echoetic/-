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
