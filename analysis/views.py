import os
import joblib
import pandas as pd
import random
from django.shortcuts import render
from django.http import JsonResponse
from django.conf import settings
from .models import TravelRecord


# 1. 首页视图
def index(request):
    return render(request, 'dashboard.html')


# 辅助函数：清洗金额（处理特殊格式数据）
def clean_currency(value):
    if pd.isna(value): return 0.0
    val_str = str(value).replace('$', '').replace(',', '').replace('USD', '').strip()
    try:
        return float(val_str)
    except:
        return 0.0


# 2. 导入数据 (保持稳定逻辑)
def import_data(request):
    try:
        csv_path = os.path.join(settings.BASE_DIR, 'Travel details dataset.csv')
        if not os.path.exists(csv_path): return JsonResponse({'status': 'error', 'message': 'CSV文件不存在'})

        try:
            df = pd.read_csv(csv_path)
        except:
            df = pd.read_csv(csv_path, encoding='gbk')

        #直接删除旅行时长为空的行
        df.dropna(subset=['Duration (days)'], inplace=True)

        #清空数据库表中已有的旧数据，避免新旧数据冲突
        TravelRecord.objects.all().delete()

        #遍历CSV每一行，将各字段转换为目标类型，并为缺失值设置默认值
        records = []
        for _, row in df.iterrows():
            try:
                rec = TravelRecord(
                    destination=str(row.get('Destination', 'Unknown')),
                    duration_days=float(row.get('Duration (days)', 0)),
                    traveler_name=str(row.get('Traveler name', 'Unknown')),
                    traveler_age=float(row.get('Traveler age', 0)),
                    traveler_gender=str(row.get('Traveler gender', 'Unknown')),
                    traveler_nationality=str(row.get('Traveler nationality', 'Unknown')),
                    accommodation_type=str(row.get('Accommodation type', 'Unknown')),
                    accommodation_cost=clean_currency(row.get('Accommodation cost')),
                    transportation_type=str(row.get('Transportation type', 'Unknown')),
                    transportation_cost=clean_currency(row.get('Transportation cost'))
                )
                records.append(rec)
            except:
                continue
        TravelRecord.objects.bulk_create(records)
        return JsonResponse({'status': 'success', 'count': len(records)})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)})


# 3. 图表数据接口 (含 3D 地球逻辑)

def get_chart_data(request):
    data = TravelRecord.objects.all()
    if not data.exists(): return JsonResponse({})

    nationality_counts = {}
    age_map = {}

    # === 1. 超级坐标字典 (包含所有 CSV 里的国籍和城市) ===
    GEO_COORD = {
        # --- 热门国家/地区 (包含形容词形式) ---
        'usa': [-95.71, 37.09], 'american': [-95.71, 37.09], 'us': [-95.71, 37.09],
        'uk': [-3.43, 55.37], 'british': [-3.43, 55.37], 'united kingdom': [-3.43, 55.37], 'scottish': [-3.43, 55.37],
        'scotland': [-3.43, 55.37],
        'china': [104.19, 35.86], 'chinese': [104.19, 35.86], 'hong kong': [114.16, 22.31], 'taiwan': [120.96, 23.69],
        'taiwanese': [120.96, 23.69],
        'japan': [138.25, 36.20], 'japanese': [138.25, 36.20],
        'korea': [127.76, 35.90], 'korean': [127.76, 35.90], 'south korea': [127.76, 35.90],
        'india': [78.96, 20.59], 'indian': [78.96, 20.59],
        'france': [2.21, 46.22], 'french': [2.21, 46.22],
        'germany': [10.45, 51.16], 'german': [10.45, 51.16],
        'italy': [12.56, 41.87], 'italian': [12.56, 41.87],
        'spain': [-3.74, 40.46], 'spanish': [-3.74, 40.46],
        'canada': [-106.34, 56.13], 'canadian': [-106.34, 56.13],
        'australia': [133.77, -25.27], 'australian': [133.77, -25.27],
        'brazil': [-51.92, -14.23], 'brazilian': [-51.92, -14.23],
        'mexico': [-102.55, 23.63], 'mexican': [-102.55, 23.63],
        'netherlands': [5.29, 52.13], 'dutch': [5.29, 52.13],
        'uae': [53.84, 23.42], 'united arab emirates': [53.84, 23.42], 'emirati': [53.84, 23.42],
        'thailand': [100.99, 15.87], 'thai': [100.99, 15.87],
        'indonesia': [113.92, -0.78], 'indonesian': [113.92, -0.78],
        'vietnam': [108.27, 14.05], 'vietnamese': [108.27, 14.05],
        'morocco': [-7.09, 31.79], 'moroccan': [-7.09, 31.79],
        'south africa': [22.93, -30.55], 'south african': [22.93, -30.55],
        'greece': [21.82, 39.07], 'greek': [21.82, 39.07],
        'new zealand': [174.88, -40.90], 'new zealander': [174.88, -40.90],
        'singapore': [103.81, 1.35],
        'cambodia': [104.99, 12.56],
        'egypt': [30.80, 26.82],

        # --- 热门城市 (Destination) ---
        'london': [-0.12, 51.50],
        'new york': [-74.00, 40.71],
        'paris': [2.35, 48.85],
        'tokyo': [139.69, 35.68],
        'sydney': [151.20, -33.86],
        'dubai': [55.27, 25.20],
        'bali': [115.18, -8.40],
        'phuket': [98.39, 7.88], 'bangkok': [100.50, 13.75],
        'seoul': [126.97, 37.56],
        'rome': [12.49, 41.90],
        'rio': [-43.17, -22.90], 'rio de janeiro': [-43.17, -22.90],
        'amsterdam': [4.90, 52.36],
        'barcelona': [2.17, 41.38],
        'berlin': [13.40, 52.52],
        'cancun': [-86.85, 21.16],
        'honolulu': [-157.85, 21.30], 'hawaii': [-157.85, 21.30],
        'cape town': [18.42, -33.92],
        'marrakech': [-7.98, 31.62],
        'edinburgh': [-3.18, 55.95],
        'athens': [23.72, 37.98],
        'santorini': [25.43, 36.39],
        'phnom penh': [104.92, 11.55],
        'auckland': [174.76, -36.84],
        'los angeles': [-118.24, 34.05],
        'vancouver': [-123.12, 49.28],
        'cairo': [31.23, 30.04]
    }

    def get_coords(n):
        """模糊匹配坐标 (增强版)"""
        n = str(n).lower().strip()
        # 1. 直接匹配
        if n in GEO_COORD: return GEO_COORD[n]
        # 2. 包含匹配 (比如 'London, UK' 匹配 'london')
        for k, v in GEO_COORD.items():
            if k in n: return v
        return None

    routes = []
    unique_destinations = set()
    unique_nationalities = set()

    for item in data:
        nat = item.traveler_nationality
        dest = item.destination

        # 收集下拉菜单用的选项
        if nat and str(nat).lower() != 'nan':
            nationality_counts[nat] = nationality_counts.get(nat, 0) + 1
            unique_nationalities.add(nat)
        if dest: unique_destinations.add(dest)

        # 收集年龄数据
        try:
            age = int(item.traveler_age)
            cost = item.accommodation_cost + item.transportation_cost
            if age not in age_map: age_map[age] = []
            age_map[age].append(cost)
        except:
            pass

        # === 3D 飞线生成 ===
        sc = get_coords(nat)  # 起点: 国籍
        ec = get_coords(dest)  # 终点: 目的地

        if sc and ec:
            # 只有当两个坐标都找到时，才画线
            routes.append({'coords': [sc, ec], 'value': 1})
        # 调试用：如果找不到坐标，可以 print 出来看看缺哪个
        # else: print(f"Missing coords for: {nat} -> {dest}")

    # 年龄排序逻辑
    sorted_ages = sorted(age_map.keys())
    avg_costs = [round(sum(age_map[a]) / len(age_map[a]), 1) for a in sorted_ages]

    return JsonResponse({
        'nationality_labels': list(nationality_counts.keys()),
        'nationality_values': list(nationality_counts.values()),
        'scatter_ages': sorted_ages,
        'scatter_costs': avg_costs,
        'routes': routes,
        # 传给前端做下拉菜单
        'dest_options': sorted(list(unique_destinations)),
        'nat_options': sorted(list(unique_nationalities))
    })

# 4. 【升级版】预测接口 (接收 6 个参数)
def predict_trip(request):
    try:
        # 获取所有特征
        age = float(request.GET.get('age', 30))
        acc_cost = float(request.GET.get('acc_cost', 1000))
        trans_cost = float(request.GET.get('trans_cost', 500))
        gender = request.GET.get('gender', 'Male')
        nationality = request.GET.get('nationality', 'American')
        destination = request.GET.get('destination', 'London, UK')

        model_path = os.path.join(settings.BASE_DIR, 'trip_model.pkl')
        if not os.path.exists(model_path):
            return JsonResponse({'status': 'error', 'message': '模型文件未找到，请先运行 train_model.py'})

        model = joblib.load(model_path)

        # 构造 DataFrame (列名必须和 train_model.py 里的一模一样)
        input_df = pd.DataFrame([{
            'Traveler age': age,
            'Accommodation cost clean': acc_cost,
            'Transportation cost clean': trans_cost,
            'Traveler gender': gender,
            'Traveler nationality': nationality,
            'Destination': destination
        }])

        pred = model.predict(input_df)[0]
        return JsonResponse({'status': 'success', 'prediction': round(pred, 1)})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)})


# 5. 【新增】推荐系统接口
def recommend_dest(request):
    try:
        budget = float(request.GET.get('budget', 2000))

        records = TravelRecord.objects.all()
        dest_stats = {}

        # 统计每个目的地的平均花费
        for r in records:
            total = r.accommodation_cost + r.transportation_cost
            if r.destination not in dest_stats: dest_stats[r.destination] = []
            dest_stats[r.destination].append(total)

        valid_dests = []
        for dest, costs in dest_stats.items():
            avg_cost = sum(costs) / len(costs)
            if avg_cost <= budget:
                valid_dests.append({'name': dest, 'avg_cost': round(avg_cost, 0)})

        if not valid_dests:
            return JsonResponse({'status': 'empty', 'message': '预算太低，建议攒攒钱再出发！'})

        # 推荐逻辑：在预算范围内，推荐最贵的（通常体验更好）
        valid_dests.sort(key=lambda x: x['avg_cost'], reverse=True)
        top_pick = valid_dests[0]

        return JsonResponse({
            'status': 'success',
            'dest_name': top_pick['name'],
            'avg_cost': top_pick['avg_cost']
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)})