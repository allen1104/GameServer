import os
from dotenv import load_dotenv
from flask import Flask, jsonify, request


from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

# 加载本地开发环境变量
load_dotenv()
app = Flask(__name__)
CORS(app)

# 数据库配置
app.config['SQLALCHEMY_DATABASE_URI'] = (
    f"mysql+pymysql://{os.getenv('DB_USER', 'user')}:{os.getenv('DB_PASSWORD', 'userpassword')}@"
    f"{os.getenv('DB_HOST', 'localhost')}/{os.getenv('DB_NAME', 'gameserver')}"
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

from models import db, PlaneGameRanking, GameStartLog
db.init_app(app)
from sqlalchemy import desc


# 查询排行榜（按分数降序）
@app.route('/rankings', methods=['GET'])
def get_rankings():
    rankings = PlaneGameRanking.query.order_by(PlaneGameRanking.score.desc()).limit(10).all()
    return jsonify([r.to_dict() for r in rankings])

# 新增分数记录
@app.route('/rankings', methods=['POST'])
def add_ranking():
    data = request.json
    print('POST /rankings 参数:', data)
    ranking = PlaneGameRanking(
        player_name=data['player_name'],
        score=data.get('score', 0),
        ip=request.remote_addr,
        browser=request.headers.get('User-Agent')
    )
    db.session.add(ranking)
    db.session.commit()
    return jsonify(ranking.to_dict()), 201

# ...existing code...

# 查询所有访问记录（按时间降序）
@app.route('/game_start_logs', methods=['GET'])
def get_game_start_logs():
    logs = GameStartLog.query.order_by(desc(GameStartLog.start_time)).all()
    return jsonify([log.to_dict() for log in logs])


# 新增访问记录
@app.route('/game_start_logs', methods=['POST'])
def add_game_start_log():
    log = GameStartLog(
        ip=request.remote_addr,
        browser=request.headers.get('User-Agent')
    )
    db.session.add(log)
    db.session.commit()
    return jsonify(log.to_dict()), 201


# 修改访问记录
@app.route('/game_start_logs/<int:log_id>', methods=['PUT'])
def update_game_start_log(log_id):
    data = request.json
    log = GameStartLog.query.get_or_404(log_id)
    log.ip = data.get('ip', log.ip)
    log.browser = data.get('browser', log.browser)
    db.session.commit()
    return jsonify(log.to_dict())

# 删除访问记录
@app.route('/game_start_logs/<int:log_id>', methods=['DELETE'])
def delete_game_start_log(log_id):
    log = GameStartLog.query.get_or_404(log_id)
    db.session.delete(log)
    db.session.commit()
    return jsonify({'result': 'success'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5050)
