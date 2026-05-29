import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

def clean_currency(value):
    if pd.isna(value): return 0.0
    val_str = str(value).replace('$', '').replace(',', '').replace('USD', '').strip()
    try:
        return float(val_str)
    except ValueError:
        return 0.0

print("1. 读取并清洗数据...")
# 确保文件名正确
df = pd.read_csv('Travel details dataset.csv')

# 清洗费用
df['Accommodation cost clean'] = df['Accommodation cost'].apply(clean_currency)
df['Transportation cost clean'] = df['Transportation cost'].apply(clean_currency)

# --- 特征工程核心 ---
# 我们现在使用 6 个特征！
# 数值特征
numeric_features = ['Traveler age', 'Accommodation cost clean', 'Transportation cost clean']
# 类别特征 (文本)
categorical_features = ['Traveler gender', 'Traveler nationality', 'Destination']

# 删除缺失值 (只要这几列有空的就删掉)
df.dropna(subset=['Duration (days)'] + numeric_features + categorical_features, inplace=True)

X = df[numeric_features + categorical_features]
y = df['Duration (days)']

print(f"   清洗后训练数据量: {len(df)} 条")

print("2. 构建机器学习管道 (Pipeline)...")
# 定义预处理步骤：
# 1. 数值类型 -> 做标准化 (StandardScaler)
# 2. 文本类型 -> 做独热编码 (OneHotEncoder)
preprocessor = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), numeric_features),
        ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features)
    ])

# 管道：先预处理，再把处理好的数据扔给线性回归
model_pipeline = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('classifier', LinearRegression())
])

print("3. 训练模型...")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model_pipeline.fit(X_train, y_train)

score = model_pipeline.score(X_test, y_test)
print(f"   模型升级完成！R2 Score: {score:.4f}")

print("4. 保存新模型...")
joblib.dump(model_pipeline, 'trip_model.pkl')
print("   成功保存支持类别特征的 'trip_model.pkl'")