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