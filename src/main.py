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