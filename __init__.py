from flask import Flask
from App.views.views import blog
from App.views.views_admin import admin
from .exts import init_exts

def create_app():
    app = Flask(__name__)

    #注册蓝图
    app.register_blueprint(blueprint=blog)  # 博客前端页面
    app.register_blueprint(blueprint=admin)  # 后台管理系统

    #配置数据库
    # db_uri = 'sqlite:///test.db'
    db_uri = 'mysql+pymysql://root:123456@localhost:3306/grbk' #mysql的配置
    app.config['SQLALCHEMY_DATABASE_URI'] = db_uri  # 配置连接数据库路径DB_URI
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False  # 禁止对象追踪修改

    #初始化插件
    init_exts(app=app)

    return app