from django.urls import path
from . import views

urlpatterns = [
    # 首页
    path('', views.index, name='index'),

    # 数据导入
    path('import_data/', views.import_data, name='import_data'),

    # 图表数据接口 (含 3D 地球)
    path('api/chart/', views.get_chart_data, name='get_chart_data'),

    # 预测接口
    path('api/predict/', views.predict_trip, name='predict_trip'),

    # 推荐系统接口
    path('recommend_dest/', views.recommend_dest, name='recommend_dest'),
]