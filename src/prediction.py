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