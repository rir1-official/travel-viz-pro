# Travel Visualization Pro / 旅行数据可视化系统

## English

A Django data-visualization demo for exploring travel records. The project
imports a small travel CSV, stores records in SQLite during local development,
and renders an interactive dashboard with geographic and demographic views.

### Features

- CSV import endpoint for travel records
- Dashboard for trip duration, destination, nationality, and cost patterns
- Model training script for simple trip-related prediction experiments
- Static visual assets for the dashboard

### Tech Stack

- Python
- Django
- Pandas
- Joblib
- HTML and CSS

### Run Locally

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

### Environment

```text
DJANGO_SECRET_KEY=change-me
DJANGO_DEBUG=1
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
```

### Compliance

This repository contains a small demo dataset and local project code only.
Local database files, virtual environments, generated caches, and personal
course documents are excluded.

---

## 中文

这是一个基于 Django 的旅行数据可视化演示项目。项目可以导入小型旅行记录
CSV，在本地开发时写入 SQLite，并通过页面展示目的地、旅行时长、国籍、
住宿和交通成本等维度。

### 功能

- 旅行记录 CSV 导入接口
- 展示旅行时长、目的地、国籍、成本等数据分布
- 用于简单预测实验的模型训练脚本
- 页面静态视觉资源

### 技术栈

- Python
- Django
- Pandas
- Joblib
- HTML / CSS

### 本地运行

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

打开 `http://127.0.0.1:8000/`。

### 环境变量

```text
DJANGO_SECRET_KEY=change-me
DJANGO_DEBUG=1
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
```

### 合规说明

仓库只包含小型演示数据和本地项目代码。已排除本地数据库文件、虚拟环境、
生成缓存和个人课程文档。
