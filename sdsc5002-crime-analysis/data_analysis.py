"""
基础数据分析脚本 - 芝加哥犯罪数据
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# 设置中文字体支持
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号

# 设置显示选项
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', 100)
pd.set_option('display.width', None)

def analyze_dataset(file_path, dataset_name):
    """
    分析单个数据集
    
    Parameters:
    -----------
    file_path : str
        数据文件路径
    dataset_name : str
        数据集名称
    """
    print("=" * 80)
    print(f"正在分析数据集: {dataset_name}")
    print("=" * 80)
    
    try:
        # 读取数据（先读取前1000行来快速查看结构）
        print("\n[1] 读取数据...")
        print(f"文件路径: {file_path}")
        
        # 尝试读取前几行来查看结构
        sample_df = pd.read_csv(file_path, nrows=1000)
        print(f"✓ 成功读取前1000行数据")
        
        # 获取完整数据的基本信息（不加载全部数据）
        print("\n[2] 数据集基本信息:")
        print(f"   - 列数: {len(sample_df.columns)}")
        print(f"   - 列名: {list(sample_df.columns)}")
        
        # 读取完整数据（如果文件不是太大）
        try:
            df = pd.read_csv(file_path)
            print(f"✓ 成功读取完整数据")
            print(f"   - 总行数: {len(df):,}")
            print(f"   - 总列数: {len(df.columns)}")
        except MemoryError:
            print("⚠ 文件太大，使用分块读取...")
            # 使用分块读取来获取总行数
            chunk_size = 10000
            total_rows = 0
            for chunk in pd.read_csv(file_path, chunksize=chunk_size):
                total_rows += len(chunk)
            print(f"   - 总行数（估算）: {total_rows:,}")
            df = sample_df  # 使用样本数据进行分析
        
        print("\n[3] 数据前5行预览:")
        print(df.head())
        
        print("\n[4] 数据类型信息:")
        print(df.dtypes)
        
        print("\n[5] 缺失值统计:")
        missing_data = df.isnull().sum()
        missing_percent = (missing_data / len(df)) * 100
        missing_df = pd.DataFrame({
            '缺失数量': missing_data,
            '缺失百分比': missing_percent
        })
        missing_df = missing_df[missing_df['缺失数量'] > 0].sort_values('缺失数量', ascending=False)
        if len(missing_df) > 0:
            print(missing_df)
        else:
            print("   ✓ 没有缺失值")
        
        print("\n[6] 数值型变量的描述性统计:")
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 0:
            print(df[numeric_cols].describe())
        else:
            print("   没有数值型变量")
        
        print("\n[7] 分类变量的唯一值统计:")
        categorical_cols = df.select_dtypes(include=['object']).columns
        for col in categorical_cols[:10]:  # 只显示前10个分类变量
            unique_count = df[col].nunique()
            print(f"   - {col}: {unique_count} 个唯一值")
            if unique_count <= 20:  # 如果唯一值不多，显示所有值
                print(f"     值: {df[col].unique()}")
        
        # 基本可视化
        print("\n[8] 生成可视化图表...")
        create_visualizations(df, dataset_name)
        
        return df
        
    except Exception as e:
        print(f"❌ 读取数据时出错: {str(e)}")
        return None

def create_visualizations(df, dataset_name):
    """
    创建基础可视化图表
    """
    try:
        # 创建图表保存目录
        import os
        os.makedirs('plots', exist_ok=True)
        
        # 1. 缺失值热力图
        if df.isnull().sum().sum() > 0:
            plt.figure(figsize=(12, 6))
            missing_data = df.isnull()
            sns.heatmap(missing_data, yticklabels=False, cbar=True, cmap='viridis')
            plt.title(f'{dataset_name} - 缺失值热力图')
            plt.tight_layout()
            plt.savefig(f'plots/{dataset_name}_missing_values.png', dpi=150, bbox_inches='tight')
            plt.close()
            print("   ✓ 已保存缺失值热力图")
        
        # 2. 数值型变量的分布（选择前几个）
        numeric_cols = df.select_dtypes(include=[np.number]).columns[:6]
        if len(numeric_cols) > 0:
            fig, axes = plt.subplots(2, 3, figsize=(15, 10))
            axes = axes.flatten()
            for i, col in enumerate(numeric_cols):
                if i < len(axes):
                    df[col].hist(bins=50, ax=axes[i], edgecolor='black')
                    axes[i].set_title(f'{col} 分布')
                    axes[i].set_xlabel(col)
                    axes[i].set_ylabel('频数')
            plt.tight_layout()
            plt.savefig(f'plots/{dataset_name}_numeric_distributions.png', dpi=150, bbox_inches='tight')
            plt.close()
            print("   ✓ 已保存数值变量分布图")
        
        # 3. 分类变量的频数统计（选择前几个）
        categorical_cols = df.select_dtypes(include=['object']).columns[:6]
        for col in categorical_cols:
            if df[col].nunique() <= 20:  # 只显示唯一值较少的分类变量
                plt.figure(figsize=(10, 6))
                value_counts = df[col].value_counts().head(15)
                value_counts.plot(kind='bar')
                plt.title(f'{col} 频数统计')
                plt.xlabel(col)
                plt.ylabel('频数')
                plt.xticks(rotation=45, ha='right')
                plt.tight_layout()
                plt.savefig(f'plots/{dataset_name}_{col}_frequency.png', dpi=150, bbox_inches='tight')
                plt.close()
                print(f"   ✓ 已保存 {col} 频数统计图")
        
    except Exception as e:
        print(f"   ⚠ 生成可视化时出错: {str(e)}")

def main():
    """
    主函数
    """
    print("\n" + "=" * 80)
    print("芝加哥犯罪数据 - 基础数据分析")
    print("=" * 80 + "\n")
    
    # 数据集路径
    datasets = [
        ("Chicage Crime Data.csv/Chicage Crime Data.csv", "Chicage_Crime_Data"),
        ("Crime_Data_from_2020_to_Present.csv/Crime_Data_from_2020_to_Present.csv", "Crime_Data_2020_Present")
    ]
    
    results = {}
    
    for file_path, dataset_name in datasets:
        try:
            df = analyze_dataset(file_path, dataset_name)
            if df is not None:
                results[dataset_name] = df
        except Exception as e:
            print(f"❌ 分析 {dataset_name} 时出错: {str(e)}")
            continue
    
    print("\n" + "=" * 80)
    print("分析完成！")
    print("=" * 80)
    print("\n提示:")
    print("- 所有可视化图表已保存到 'plots' 目录")
    print("- 如需进一步分析，可以使用返回的DataFrame对象")
    
    return results

if __name__ == "__main__":
    results = main()

