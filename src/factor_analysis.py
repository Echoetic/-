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