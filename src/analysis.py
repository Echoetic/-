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